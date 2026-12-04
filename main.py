import json,os,re,sys
W=re.compile(r'[^\W_]+')
# v3: mood lists trimmed to 2 words each (only 1st/2nd are ever used).
M={'happy':'yay wonderful','sad':'sorry hug','tired':'rest nap','anxious':'breathe steady','angry':'vent unfair','excited':'thrilling buzzing','lonely':'company together','bored':'game puzzle'}
def w(s):return W.findall(s)
def nm(s):return [x for x in w(s) if x!='I' and x[0].isupper()]
def an(c):
 try:
  n=c['name'];m=c['mood'];h=c['history'];s=c['message']
 except Exception:return {'reply':"Hello there, I'm here for you.",'remember':[]}
 mw={x.lower() for x in w(s) if len(x)>=3}
 u=[x[6:] for x in h if x.startswith('user: ')]
 r=[]
 for l in [x for x in u if any(len(y)>=3 and y.lower() in mw for y in w(x))]:
  for x in nm(l):
   if x not in r:r.append(x)
 t=['tell me more, please.',"i'm here with you.",'that sounds like a lot.'][(len(s)+len(h))%3]
 L=M.get(m,'yay wonderful').split()
 # rule 8: rebuild with 2nd mood word if reply repeats last companion line.
 def mk(d):return f"{n}, {d}! "+('I remember '+', '.join(r)+'.' if r else t)
 y=mk(L[0])
 p=[x[11:] for x in h if x.startswith('companion: ')]
 q=[x.lower() for x in w(p[-1])] if p else []
 if q and [x.lower() for x in w(y)]==q:
  y=mk(L[1])
  if [x.lower() for x in w(y)]==q:y+=' again'
 # v3 rule 7 fix: pack all message names into <=100-char entries; v2 kept one
 # name per entry capped at 10, so an 11th name was dropped and failed rule 7.
 R=[]
 for x in dict.fromkeys(nm(s)):
  if R and len(R[-1])+len(x)+2<=100:R[-1]+= ', '+x
  else:R.append('met '+x)
 return {'reply':y,'remember':R[:10]}
def main():
 d=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 if os.path.isdir(d):
  os.makedirs(o,exist_ok=True)
  for f in sorted(os.listdir(d)):
   if f.endswith('.in'):
    try:c=json.load(open(os.path.join(d,f),encoding='utf-8'))
    except Exception:c=None
    open(os.path.join(o,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps(an(c),separators=(',',':'))+'\n')
 else:
  try:c=json.loads(sys.stdin.readline())
  except Exception:c=None
  sys.stdout.write(json.dumps(an(c),separators=(',',':'))+'\n')
main()
