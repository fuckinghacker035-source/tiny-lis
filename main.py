import os
from bisect import*
i=os.listdir('/input')[0]
d=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*next(d):
 p=[]
 for x in[next(d)for _ in[0]*next(d)]:
  j=bisect_left(p,x);p[j:j+1]=[x]
 print(len(p),file=f)
