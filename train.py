arv=list(map(int,input().strip('[]').split(',')))
dep=list(map(int,input().strip('[]').split(',')))

n=len(arv)
for k in range(n):
    for m in range(n-k-1):
        if arv[m]>arv[m+1]:
            arv[m],arv[m+1]=arv[m+1],arv[m]
            dep[m],dep[m+1]=dep[m+1],dep[m]
max1=1;temp=1;ptr=0
curmaxdep=dep[0]
maxfound=False
for i in range(1,n):
    if arv[i]<dep[i-1] or arv[i]<curmaxdep:
        temp+=1
        if dep[i-1]>curmaxdep:
            curmaxdep=dep[i-1]
    else:
        max1=temp
        temp=1
        maxfound=True
    
print(max1) if maxfound else print(temp)