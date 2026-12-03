import json,os,re
M={'happy':'yay wonderful delighted celebrate glad sunshine'.split(),'sad':'sorry hug comfort gentle tissues heart'.split(),'tired':'rest nap cozy recharge cheer pillow'.split(),'anxious':'breathe steady safe calm slowly grounded'.split(),'angry':'vent unfair fuming rant frustrating steam'.split(),'excited':'thrilling buzzing woohoo eager ecstatic hype'.split(),'lonely':'company together friend beside alone visit'.split(),'bored':'game puzzle adventure explore riddle quest'.split()}
W=re.compile(r'[^\W_]+')
w=lambda s:W.findall(s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if x.endswith('.in')][0]
d=json.load(open(I+'/'+f))
a,b,h,m=d['name'],d['mood'],d['history'],d['message']
g={x.lower()for x in w(m)if len(x)>=3}
u=[]
for t in h:
 if t[:6]=='user: 'and any(len(x)>=3 and x.lower()in g for x in w(t[6:])):u.append(t[6:])
r=[]
for t in u:
 for x in n(t):
  if x not in r:r.append(x)
y=[]
for x in n(m):
 if x not in y:y.append(x)
def R(v):return f"{a}, {v} sweetheart"+(', with '+', '.join(r)if r else', tell me more')
s=R(M[b][0])
c=[x[11:]for x in h if x[:11]=='companion: ']
if c and[x.lower()for x in w(s)]==[x.lower()for x in w(c[-1])]:s=R(M[b][1])
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':y})+'\n')
