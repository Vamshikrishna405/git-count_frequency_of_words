s = input('Enter the string : \n').lower().split()
d = {}
for i in s:
    d[i] = d.get(i,0)+1
for k in sorted(d.keys()):
    print(k,':',d[k])