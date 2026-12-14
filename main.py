import os
g=os.getenv
I=g('MAKEFUN_INPUT_DIR')or'/input'
O=g('MAKEFUN_OUTPUT_DIR')or'/output'
n=os.listdir(I)[0]
w=open(I+'/'+n).read().split()
t=int(w[0]);i=1;o=[]
while t:
 t-=1
 R,C=map(int,w[i:i+2]);i+=2
 G='#'.join(w[i:i+R]);i+=R
 s,e=map(G.find,'SE')
 d={s:0};q=[s]
 for x in q:
  if x==e:break
  for y in(x-1,x+1,x-C-1,x+C+1):
   if G[y:y+1]>'#'and y not in d and y>=0:
    d[y]=d[x]+1;q.append(y)
 o+=[str(d.get(e,-1))]
open(O+'/'+n[:-2]+'out','w').write('\n'.join(o))
