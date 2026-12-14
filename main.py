import bisect,glob
a=map(int,open(f:=glob.glob('/input/*')[0]).read().split()[1:])
o=open('/output'+f[6:-2]+'out','w')
for n in a:
 t=[]
 for x in map(next,[a]*n):t[(i:=bisect.bisect(t,x-1)):i+1]=[x]
 print(len(t),file=o)