import json,re,os
p,=os.listdir('/input')
n,m,h,s=json.load(open('/input/'+p)).values()
w=re.compile(r'[^\W_]+').findall
def names(a):return {x for x in a if x!='I' and x[0].isupper() and x[0].isalpha()}
def keys(a):return {x.lower() for x in a if len(x.encode('utf-16'))>6}
a=w(s)
k=keys(a)
b=next((w(l[11:]) for l in h[::-1] if l[0]=='c'),[])
c='yay hug nap calm vent hype friend game'.split()['ap ad ir nx ng xc on or'.index(m[1:3])//3]
r=[c,n]
if b and b[0].lower()==c:r.reverse()
r+=sorted(names(x for l in h if l[0]=='u' and k&keys(q:=w(l[6:])) for x in q)-set(w(n)))
z=[]
for x in sorted(names(a),key=lambda x:(-len(x),x)):
 for i,y in enumerate(z):
  if len(x+y)<100:
   z[i]=y+' '+x
   break
 else:z.append(x)
json.dump(dict(reply=' '.join(r),remember=z),open('/output/'+p[:-2]+'out','w'))
