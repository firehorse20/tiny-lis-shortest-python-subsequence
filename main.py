import os
import bisect
m=map(int,open(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'+(f:=os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0])).read().split());r=''
for _ in range(next(m)):
 t=[]
 for _ in range(next(m)):_=bisect.bisect_left(t,x:=next(m));t[_:_+1]=x,
 r+=f'{len(t)}\n'
open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(r)