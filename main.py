import bisect,glob;f,=glob.glob('/input/*');out=open(f.replace('in','out'),'w')
for line in[*open(f)][2::2]:
 d=[]
 for value in map(int,line.split()):d[(j:=bisect.bisect(d,value-1)):j+1]=value,
 print(len(d),file=out)