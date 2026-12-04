import json,re,sys
from pathlib import Path
from unicodedata import category

if len(sys.argv)>1:
 i,o=map(Path,sys.argv[1:3])
else:
 i,=Path('/input').glob('*.in')
 o=Path('/output')/(i.stem+'.out')
with i.open(encoding='utf-8') as f:
 c=json.loads(f.readline())
w=re.compile(r'[^\W_]+').findall
def names(a):
 return (s for s in a if s!='I' and category(s[0])=='Lu')
def keys(a):
 return {s.lower() for s in a if len(s.encode('utf-16-le'))>=6}
n=c['name']
m=w(c['message'])
k=keys(m)
p=[]
r={}
for h in c['history']:
 if h.startswith('user: '):
  a=w(h[6:])
  if k&keys(a):
   r.update(dict.fromkeys(names(a)))
 else:
  p=w(h[11:])
t='yay sorry rest breathe vent woohoo beside game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(c['mood'])]
a=''.join(' '+s for s in r if s not in w(n))
s=f'{n}, {t}!'+a
if [x.lower() for x in w(s)]==[x.lower() for x in p]:
 s=f'{t}! {n}'+a
b=list(dict.fromkeys(names(m)))
if len(b)>10:
 a,b=b,[]
 for x in sorted(a,key=len,reverse=True):
  for j,y in enumerate(b):
   if len(y)+len(x)<100:
    b[j]+=' '+x
    break
  else:
   b.append(x)
o.write_text(json.dumps(dict(reply=s,remember=b))+'\n',encoding='utf-8')
