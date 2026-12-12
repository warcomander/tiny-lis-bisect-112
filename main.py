import bisect,glob;f,=glob.glob('/input/*');o=open(f.replace('in','out'),'w')
for s in[*open(f)][2::2]:d=[]
 for x in map(int,s.split()):d[j:=bisect.bisect(d,x-1):j+1]=x,
 print(len(d),file=o)