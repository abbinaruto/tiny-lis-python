import bisect,glob
i=glob.glob('/input/*')[0];w=open(f'/output/{i[7:-2]}out','w').write;d=map(int,open(i).read().split());next(d)
for n in d:
 t=[]
 for x in map(next,[d]*n):j=bisect.bisect_left(t,x);t[j:j+1]=x,
 w(f'{len(t)}\n')