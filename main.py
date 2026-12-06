import json,os,re
W=re.compile(r'[^\W_]+')
w=W.findall
M={'happy':'yay wonderful','sad':'sorry hug','tired':'rest nap','anxious':'breathe steady','angry':'vent unfair','excited':'thrilling buzzing','lonely':'company together','bored':'game puzzle'}
k=lambda s:[x.lower()for x in w(s)]
def nm(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
def an(c):
 try:n,m,h,s=c['name'],c['mood'],c['history'],c['message']
 except:return{'reply':'H','remember':[]}
 mw={x.lower()for x in w(s)if len(x)>=3}
 r=[]
 for x in h:
  if x[:6]=='user: 'and any(len(y)>=3 and y.lower()in mw for y in w(x[6:])):r+=[y for y in nm(x[6:])if y not in r]
 t=['tell me more, please.',"i'm here with you.",'that sounds like a lot.'][(len(s)+len(h))%3]
 a,b=M[m].split()
 mk=lambda d:f"{n}, {d}! "+('I remember '+', '.join(r)+'.'if r else t)
 y=mk(a)
 p=[x[11:]for x in h if x[:11]=='companion: ']
 q=k(p[-1])if p else[]
 if q and k(y)==q:
  y=mk(b)
  if k(y)==q:y+=' again'
 R=[]
 for x in dict.fromkeys(nm(s)):
  if R and len(R[-1])+len(x)<99:R[-1]+=', '+x
  else:R.append('met '+x)
 return{'reply':y,'remember':R[:10]}
j=lambda c:json.dumps(an(c),separators=(',',':'))
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
if os.path.isdir(d):
 os.makedirs(o,511,1)
 for f in os.listdir(d):
  if f[-3:]=='.in':
   try:c=json.load(open(d+'/'+f,'rb'))
   except:c=None
   open(o+'/'+f[:-3]+'.out','w').write(j(c)+'\n')
else:
 try:c=json.loads(input())
 except:c=None
 print(j(c))
