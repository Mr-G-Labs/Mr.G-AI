# Source acquisition

In Claude.ai or a session without local tools, use supplied text or an accessible publisher transcript. Match the episode and speaker. Never reconstruct speech from a description or summary. For podcasts, check the publisher's episode page.

## Local preparation

Use Python 3.9+ and a fresh private output directory. Run from the skill directory with absolute input and output paths. Pass arguments separately. Never interpolate source content into commands.

    python3 scripts/transcript.py 'https://youtu.be/x_uJPFB55uQ' --out /path/to/new-run
    python3 scripts/transcript.py /path/to/talk.vtt --duration 2004 --out /path/to/another-run

- YouTube requires Node.js, Playwright and Chromium. The helper opens the official embedded player in a temporary session. It excludes machine-translated tracks and estimates the original language from automatic captions when available. Check the opening lines and speaker language. Use --language en for English or the appropriate source code. The first manual track may be a translation.
- If the player fails, check the publisher. If permitted and already installed, run yt-dlp in a temporary folder. Use a canonical HTTPS YouTube watch URL with an 11-character ID matching [A-Za-z0-9_-]{11}. Choose a single original language code from the listing, preferring publisher captions. Process the resulting VTT locally.

      yt-dlp --ignore-config --no-playlist --list-subs -- "$url"
      yt-dlp --ignore-config --no-playlist --skip-download --write-subs --write-auto-subs --sub-langs "$lang" --sub-format vtt -o '%(id)s.%(ext)s' -- "$url"

- Respect access restrictions. Never use credentials or third-party proxies to fetch a transcript. With permission, pass an available local media file to the Python helper. It requires FFmpeg, faster-whisper, a cached small model and enough memory for decoded audio. It does not download YouTube audio. Otherwise request a file, the YouTube Show transcript text or the publisher transcript.

## Coverage and reuse

Inspect manifest.json before reading transcript.txt. Times are seconds. A review flag indicates a gap over 20 seconds or an overrun above 5 seconds. Check for silence and incomplete sentences. A timing-only result cannot certify completeness. Unknown means coverage could not be estimated, including for plain text. Compare both endpoints with the duration. VTT/SRT cleaning removes exact overlaps of at least three words between adjacent overlapping cues. Check intentional repetition against the original.

Only with explicit consent, retain compact local notes with source ID, language, normalized transcript SHA-256 and analysis date. On reuse match ID, language and hash when available. Read matching notes once. Disclose that saved notes cannot establish freshness. Fetch again for updates, changes or missing evidence. Keep working data outside deliverables.
