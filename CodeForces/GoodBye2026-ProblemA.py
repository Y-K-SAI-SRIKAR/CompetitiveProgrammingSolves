#T : O(n*n)
#S : O(n)

t = int(input())
for a in range(t):
    n = int(input())
    arr = list(map(int,input().split()))
    hm = {}
    c=0
    for i in range(n):
        for j in range(n):
            k = arr[i]+arr[j]
            if k not in hm and k in arr:
                hm[k]=1
                c+=1
            else:
                continue
    print(c)