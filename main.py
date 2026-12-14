import glob, bisect
n, = glob.glob('/input/*')
for line in list(open(n))[2::2]:
    row = []
    for value in map(int, line.split()):
        row[(i:=bisect.bisect(row, value-1)):i + 1] = value,
    print(len(row), file = open(n.replace('in', 'out'), 'a'))