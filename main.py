import json,os,re
W=re.compile(r'[^\W_]+').findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
N=lambda s:[w for w in W(s) if w!='I' and w[0].isupper()]
def s(c):
 m=c['message'];g={w.lower() for w in W(m) if len(w)>2}
 u=[h[6:] for h in c['history'] if h[:6]=='user: ']
 p=[h[11:] for h in c['history'] if h[:11]=='companion: ']
 d=[]
 for l in u:
  if any(len(w)>2 and w.lower() in g for w in W(l)):d+=N(l)
 d=list(dict.fromkeys(d))
 r=f"Oh {c['name']}, {M[c['mood']]}!"+(f" I remember {' '.join(d)}." if d else " I'm here with you.")
 if p:
  v=[w.lower() for w in W(p[-1])]
  while [w.lower() for w in W(r)]==v:r+=' again'
 e=[]
 for n in dict.fromkeys(N(m)):
  if e and len(e[-1])+1+len(n)<101:e[-1]+=' '+n
  else:e.append(n)
 return {'reply':r,'remember':e}
o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
i=os.environ.get('MAKEFUN_INPUT_DIR','/input')
os.makedirs(o,exist_ok=True)
for f in os.listdir(i):
 if f.endswith('.in'):
  a=s(json.load(open(i+'/'+f,encoding='utf-8')))
  open(o+'/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps(a,ensure_ascii=False)+'\n')
