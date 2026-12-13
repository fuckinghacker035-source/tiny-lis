import os
from bisect import*
i=os.listdir('/input')[0]
d=iter(map(int,open('/input/'+i).read().split()))
o=[]
for _ in range(next(d)):
 p=[]
 for x in[next(d)for _ in range(next(d))]:
  j=bisect_left(p,x);p[j:j+1]=[x]
 o+=len(p),
open('/output/'+i[:-2]+'out','w').write('\n'.join(map(str,o)))

