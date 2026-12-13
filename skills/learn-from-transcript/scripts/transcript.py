"""Prepare local text, local speech or public YouTube captions. Python 3.9+."""
import argparse, hashlib, html, json, math, os, re, subprocess, tempfile
from pathlib import Path
from urllib.parse import urlsplit, parse_qs

def video_id(url):
    u=urlsplit(url)
    if u.scheme!='https' or u.netloc not in ('youtu.be','youtube.com','www.youtube.com','m.youtube.com','www.youtube-nocookie.com','music.youtube.com'):
        raise ValueError('Expected public HTTPS YouTube link')
    if u.hostname=='youtu.be':
        v=u.path[1:]
    elif u.path=='/watch':
        v=parse_qs(u.query).get('v',[''])[0]
    else:
        v=re.sub(r'^/(shorts|embed|live)/','',u.path)
    if not re.fullmatch('[a-zA-Z0-9_-]{11}',v):
        raise ValueError('Invalid video ID')
    return v

def seconds(t):
    n=0
    for part in t.replace(',','.').split(':'):
        n=n*60+float(part)
    return n

def read_file(path):
    if path.suffix.lower()=='.txt':
        return dict(rows=[[None,None,x] for x in path.read_text('utf-8-sig').splitlines() if x.strip()])
    if path.suffix.lower() in ('.vtt','.srt'):
        rows=[]
        for block in re.split(r'\n[ \t]*\n',path.read_text('utf-8-sig').strip()):
            if block.startswith(('WEBVTT','NOTE','STYLE','REGION')) and '-->' not in block:
                continue
            match=re.fullmatch(r'(?:[^\n]*\n)?([\d:.,]+)\s+-->\s+([\d:.,]+)[^\n]*\n(.+)',block,re.S)
            if not match or '-->' in match[3]:
                raise ValueError('Malformed timed cue. Check original file.')
            rows.append([seconds(match[1]),seconds(match[2]),html.unescape(re.sub('<[^>]*>','',match[3]))])
        return dict(rows=rows,rolling=True)
    if path.suffix.lower() not in ('.mp3','.wav','.mp4','.m4a','.ogg','.ogv','.webm','.flac','.mov','.mkv'):
        raise ValueError('Unsupported file type')
    from faster_whisper import WhisperModel
    model=WhisperModel('small',device='cpu',compute_type='int8',local_files_only=True)
    with tempfile.TemporaryDirectory() as tmp:
        wav=tmp+'/audio.wav'
        subprocess.run(['ffmpeg','-nostdin','-v','error','-protocol_whitelist','file','-i',str(path.resolve()),'-vn','-ar','16000','-ac','1',wav],check=True,timeout=1800)
        import numpy as np, wave
        with wave.open(wav,'rb') as audio:
            samples=np.frombuffer(audio.readframes(audio.getnframes()),dtype='<i2').astype('float32')/32768.0
        segments,meta=model.transcribe(samples,task='transcribe',vad_filter=True,language=args.language)
        return dict(rows=[[s.start,s.end,s.text] for s in segments],automatic=True,duration=meta.duration,language=meta.language)

def prepare(data):
    lines=[]
    gaps=[]
    prev=[]
    first=end=last_start=None
    removed=0
    for a,b,s in data.pop('rows'):
        words=s.split()
        if not words: continue
        if a is not None:
            if not 0<=a<=b or not math.isfinite(b) or (last_start is not None and a<last_start):
                raise ValueError('Invalid cue order or time')
            if first is None: first=a
            if a-(end or 0)>20: gaps.append([end or 0,a])
            if data.get('rolling') and end is not None and a<prev_end:
                for k in range(min(len(words),len(prev)),2,-1):
                    if prev[-k:]==words[:k]:
                        removed+=k
                        words=words[k:]
                        break
            prev=s.split()
            prev_end=b
            end=max(end or 0,b)
            last_start=a
        if words:
            lines.append(('' if a is None else f'[{a:.2f}] ')+' '.join(words))
    if not lines: raise ValueError('No speech text retrieved')
    duration=args.duration or data.get('duration')
    if duration and end is not None and duration-end>20: gaps.append([end,duration])
    status='unknown' if not duration or end is None else ('review' if gaps or end>duration+5 else 'timing-only')
    body='\n'.join(lines)+'\n'
    data.update(duration=duration,start=first,end=end,gaps_over_20s=gaps,status=status,lines=len(lines),removed_words=removed,sha256=hashlib.sha256(body.encode()).hexdigest())
    return body

if __name__=='__main__':
    os.umask(0o077)
    p=argparse.ArgumentParser()
    p.add_argument('source')
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--language')
    p.add_argument('--duration',type=float)
    args=p.parse_args()
    try:
        if args.language and not re.fullmatch('[a-zA-Z][a-zA-Z0-9-]{0,24}',args.language): p.error('Invalid language')
        if args.duration is not None and not 0<args.duration<float('inf'): p.error('Invalid duration')
        if args.out.exists(): p.error('Choose a new output directory')
        if '://' in args.source:
            vid=video_id(args.source)
            result=subprocess.run(['node',str(Path(__file__).with_name('player.cjs')),vid]+([args.language] if args.language else []),stdout=subprocess.PIPE,timeout=75,check=True)
            data=json.loads(result.stdout)
            data.update(source=vid)
        else:
            path=Path(args.source)
            if not path.is_file(): p.error('Expected a local file')
            data=read_file(path)
            data.update(source=path.name)
        body=prepare(data)
        args.out.mkdir(mode=0o700)
        (args.out/'transcript.txt').write_text(body,encoding='utf8')
        (args.out/'manifest.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
        print({k:data.get(k) for k in ['source','language','automatic','duration','start','end','lines','status','removed_words']},'gaps',len(data['gaps_over_20s']))
    except (ValueError,ImportError,OSError,subprocess.SubprocessError,RuntimeError) as e:
        p.error(str(e))
