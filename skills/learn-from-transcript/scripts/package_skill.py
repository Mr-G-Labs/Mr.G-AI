"""Conservative text-only packaging for generated skills after human review."""
import re, sys, zipfile
from pathlib import Path

def check(condition,reason):
    if not condition: raise SystemExit(reason)

unsafe=re.compile(r"""(?ix)
    !\s*`|\$\(|<!--|<\s*(script|iframe|system|developer)\b|javascript:|
    [\x00-\x08\x0b-\x1f\u200b-\u200f\u202a-\u202e\u2066-\u2069\ufeff]|
    allowed-tools\s*:|bypassPermissions|dangerously-skip-permissions|
    sk-[a-z0-9_-]{16,}|gh[pousr]_[a-z0-9]{20,}|AKIA[A-Z0-9]{16}|
    BEGIN\s+[^\n]*PRIVATE\s+KEY|(?:api[_-]?key|password|token|secret)\s*[:=]\s*\S+|
    ignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions|
    تجاهل\s+(?:كل\s+)?(?:التعليمات|الإذن|الأوامر)|(?:curl|wget)\b[^\n]*\|\s*(?:ba)?sh
""")
def package(root,out):
    name=root.name
    check(root.is_dir() and not root.is_symlink() and len(name)<=64 and re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*',name),'Invalid folder')
    check(out.suffix=='.zip' and root.resolve() not in out.resolve().parents,'Use a separate ZIP path')
    files={}
    for f in root.rglob('*'):
        rel=f.relative_to(root).as_posix()
        check(not f.is_symlink(),'Symlink rejected')
        if rel=='references' and f.is_dir(): continue
        check(f.is_file() and (rel=='SKILL.md' or re.fullmatch(r'references/[a-z0-9-]+\.md',rel)),'Unexpected file')
        body=f.read_text(encoding='utf8')
        check(body.strip() and not unsafe.search(body),'Review unsafe or empty content in '+rel)
        files[rel]=body
    m=re.fullmatch(r'---\nname: '+re.escape(name)+r'\ndescription: ([^\n]{1,1024})\n---\n(.+)',files.get('SKILL.md',''),re.S)
    check(m and m[2].strip() and m[1][0].isalpha() and ': ' not in m[1] and ' #' not in m[1] and not re.search('[<>]',m[1]),'Check YAML and skill body')
    for rel,body in files.items():
        for link in re.findall(r'\]\(([^)]+)\)',body):
            if link.startswith(('https://','#')): continue
            check((Path(rel).parent/link.split('#')[0]).as_posix() in files,'Missing or unsafe reference')
    with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED) as z:
        for rel,body in files.items(): z.writestr(name+'/'+rel,body)
    with zipfile.ZipFile(out) as z: check(z.testzip() is None,'ZIP failed')
    print('Packaged',len(files),'reviewed files')
if __name__=='__main__':
    if len(sys.argv)!=3: raise SystemExit('Expected skill-folder new.zip')
    package(Path(sys.argv[1]),Path(sys.argv[2]))
