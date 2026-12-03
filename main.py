import json,os,re,sys
W=re.compile(r'[^\W_]+')
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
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
 # v2: rule 8 guard -- v1 repeated the last companion line word for word when
 # it was planted in v1's own shape (name + 1st mood word + recalled names);
 # switch to the 2nd mood word, else append ' again', until it differs.
 def mk(d):return f"{n}, {d}! "+('I remember '+', '.join(r)+'.' if r else t)
 y=mk(L[0])
 p=[x[11:] for x in h if x.startswith('companion: ')]
 q=[x.lower() for x in w(p[-1])] if p else []
 if q and [x.lower() for x in w(y)]==q:
  y=mk(L[1])
  if [x.lower() for x in w(y)]==q:y+=' again'
 return {'reply':y,'remember':['met '+x for x in dict.fromkeys(nm(s))][:10]}
def main():
 d=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
 if os.path.isdir(d):
  os.makedirs(o,exist_ok=True)
  for f in sorted(os.listdir(d)):
   if f.endswith('.in'):
    try:c=json.load(open(os.path.join(d,f),encoding='utf-8'))
    except Exception:c=None
    open(os.path.join(o,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps(an(c),ensure_ascii=False,separators=(',',':'))+'\n')
 else:
  try:c=json.loads(sys.stdin.readline())
  except Exception:c=None
  sys.stdout.write(json.dumps(an(c),ensure_ascii=False,separators=(',',':'))+'\n')
main()
