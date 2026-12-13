'use strict';
const { chromium } = require('playwright');
const { createServer } = require('node:http');
const fs = require('node:fs');

async function getCaptions(id, preferred) {
  if (!/^[\w-]{11}$/.test(id) || (preferred && !/^[a-zA-Z][a-zA-Z0-9-]{0,24}$/.test(preferred))) {
    throw new Error('Invalid video ID or language');
  }
  const proxy = process.env.HTTPS_PROXY || process.env.https_proxy;
  const browser = await chromium.launch({
    executablePath: fs.existsSync('/usr/bin/chromium') ? '/usr/bin/chromium' : undefined,
    proxy: proxy ? {server: proxy, bypass: '127.0.0.1,localhost'} : undefined,
  });
  const server = createServer((req, res) => {
    res.setHeader('Content-Type', 'text/html');
    const query = new URLSearchParams({autoplay:'1', mute:'1', cc_load_policy:'1'});
    if (preferred) { query.set('cc_lang_pref', preferred); query.set('hl', preferred); }
    res.end('<iframe width="720" height="420" allow="autoplay" src="https://www.youtube-nocookie.com/embed/' +
      id + '?' + query + '"></iframe>');
  });
  try {
    await new Promise((resolve, reject) => {
      server.once('error', reject);
      server.listen(0, '127.0.0.1', resolve);
    });
    const page = await browser.newPage();
    let resolveTrack;
    const ready = new Promise(resolve => { resolveTrack = resolve; });
    const info = {};
    await page.route('https://**/*', async route => {
      try {
        const url = new URL(route.request().url());
        if (url.hostname !== 'www.youtube-nocookie.com') return await route.abort();
        const response = await route.fetch({maxRedirects:0, timeout:10000});
        if (url.pathname === '/youtubei/v1/player' && response.ok()) {
          const details = await response.json();
          if (details.videoDetails?.videoId === id) {
            info.title = details.videoDetails.title;
            info.duration = Number(details.videoDetails.lengthSeconds);
            const tracks = details.captions?.playerCaptionsTracklistRenderer?.captionTracks || [];
            const original = tracks.find(t => t.kind === 'asr');
            info.detected = original?.languageCode;
            info.languages = tracks.map(t => t.languageCode);
          }
        }
        if (url.pathname === '/api/timedtext' && response.ok() &&
            url.searchParams.get('v') === id && !url.searchParams.has('tlang')) {
          const data = await response.json();
          const rows = (data.events || []).filter(e => e.segs?.some(s => s.utf8?.trim()))
            .map(e => [e.tStartMs / 1000, (e.tStartMs + e.dDurationMs) / 1000,
              e.segs.map(s => s.utf8 || '').join('')]);
          if (rows.length) resolveTrack({rows, language:url.searchParams.get('lang'),
            automatic:url.searchParams.get('kind') === 'asr'});
        }
        await route.fulfill({response});
      } catch {
        await route.abort().catch(() => {});
      }
    });
    await page.goto('http://127.0.0.1:' + server.address().port, {waitUntil:'domcontentloaded',timeout:15000});
    const track = await Promise.race([ready, page.waitForTimeout(15000)]);
    return {...info, ...track};
  } finally {
    server.close();
    await browser.close();
  }
}

(async () => {
  const [id, requested] = process.argv.slice(2);
  const first = await getCaptions(id, requested);
  const target = requested || first.detected;
  const sameLanguage = (a,b) => a?.split('-')[0] === b?.split('-')[0];
  let result = first;
  if (target && !sameLanguage(first.language, target) && !requested) {
    const second = await getCaptions(id, target);
    if (second.rows) result = {...first, ...second};
  }
  if (!result.rows || (target && !sameLanguage(result.language,target))) {
    throw new Error('No matching caption track. Available: ' + (first.languages || []).join(', '));
  }
  process.stdout.write(JSON.stringify(result));
})().catch(error => {
  console.error(error.message.split('\n')[0]);
  process.exitCode = 1;
});
