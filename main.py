import bisect,glob
f,=glob.glob('/input/*')
for s in[*open(f)][2::2]:
 d=[]
 for value in map(int,s.split()):d[j:=bisect.bisect(d,value-1):j+1]=value,
 print(len(d),file=open(f.replace('in','out'),'a'))