n = int(input())
c = list(map(int,input().split()))
tosa = []
for i in range(len(c)-1):
    k = c[i] - c[i+1]
    tosa.append(k)
    
pp = tosa.count(tosa[0])   
if pp == len(tosa):
    print("Yes")
else:
    print("No")
    
tohi = []
for m in range(len(c)-1):
    sa = c[m+1] / c[m] 
    tohi.append(sa)
    
hi = tohi.count(tohi[0])    
if hi == len(tohi):
    print("Yes")
else:
    print("No")
    
    
