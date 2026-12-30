#T : O(n)
#s : O(n)


t = int(input())
for _ in range(t):
    n,x = map(int,input().split())
    arr = list(map(int,input().split()))
    freq={}
    for i in range(n):
        if arr[i] not in freq:
            freq[arr[i]]=1
        else:
            freq[arr[i]]+=1
    s=sum(arr)
    d=x-s
    if freq[d]==1:
        print("Yes")
    else:
        print("No")