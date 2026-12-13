from bisect import*
from glob import*
i=glob('/input/*')[0];d=map(int,open(i).read().split());next(d);o=''
for n in d:
 t=[]
 for _ in range(n):x=next(d);j=bisect_left(t,x);t[j:j+1]=x,
 o+=f'{len(t)}\n'
open('/output/'+i[7:-2]+'out','w').write(o)
