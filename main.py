import json,re
from glob import glob
from unicodedata import category

path,=glob('/input/*.in')
wanted,mood,history,message=json.loads(open(path,'rb').read()).values()
words=re.compile(r'[^\W_]+').findall

def names(tokens):
 return (x for x in tokens if category(x[0])=='Lu' and x!='I')

def keys(tokens):
 return {x.lower() for x in tokens if len(x.encode('utf-16-le'))>4}

tokens=words(message)
topics=keys(tokens)
recall=[]
previous=[]
for line in history:
 turn=words(line.split(': ',1)[1])
 if line[0]=='c':
  previous=turn
 elif topics&keys(turn):
  recall.extend(names(turn))

moods='happy sad tired anxious angry excited lonely bored'.split()
word='yay hug nap calm vent hype friend game'.split()[moods.index(mood)]
reply=[word,wanted]
if previous and previous[0].lower()==word:
 reply.reverse()
reply.extend(x for x in dict.fromkeys(recall) if x not in words(wanted))

remember=[]
for x in sorted(dict.fromkeys(names(tokens)),key=len,reverse=True):
 for j,entry in enumerate(remember):
  if len(entry+x)<100:
   remember[j]+=' '+x
   break
 else:
  remember.append(x)

json.dump(dict(reply=' '.join(reply),remember=remember),open('/output/'+path[7:-2]+'out','w'))
