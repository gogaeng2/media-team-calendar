"""팀원용 페이지 만들기: python3 build_guest.py code.txt <Firebase 데이터베이스 주소> index.html"""
import sys,re,json,base64
from pathlib import Path
s=(Path(__file__).parent/'leader.html').read_text()
c=re.sub(r'\s','',open(sys.argv[1]).read());assert c.startswith('MT1.')
g=json.loads(base64.b64decode(c[4:]))
B=lambda e:e is None or (set(e)=={'s','i','d'} and all(re.fullmatch(r'[A-Za-z0-9+/=]+',v) for v in e.values()))
assert set(g)=={'core','lead','mail'} and B(g['core']) and B(g['lead']) and all(map(B,g['mail'])) and len(g['mail'])<=9
db=sys.argv[2].rstrip('/')
assert re.fullmatch(r'https://[a-z0-9.-]+\.(firebaseio\.com|firebasedatabase\.app)|http://localhost:\d+',db),db
g['db']=db
def sub(p,r,n=1):
    global s
    s,k=re.subn(p,lambda m:r,s,flags=re.S);assert k==n,(p,k)
sub(r'GUEST=null','GUEST='+json.dumps(g))
sub(r"gifts:Array\.from.*?,\nletter:`.*?`\}","gifts:Array(9).fill(''),letter:''}")
sub(r'<title>.*?</title>','<title>미디어팀 송별의 밤</title>')
sub(r'<meta name="claude:search" content=".*?">','<meta name="claude:search" content="A year-end party advent calendar for a media team, opened by each guest on their own phone. A start code unlocks nine shuttered windows spelling MEDIA TEAM on a snowy brick house at night; the front door then plays film-style ending credits, and each guest opens a personal letter with their own password. Also: 어드벤트 캘린더, 송년회 이벤트.">')
assert '선물을 적어' not in s and '팀장 드림' not in s
open(sys.argv[3],'w').write(s);print('ok',len(s),'mail',len([m for m in g['mail'] if m]))
