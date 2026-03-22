currency=[2000,500,200,100,50,20,10,5,2,1]
n=len(currency)
N=int(input())
flst=[]
templst=[]
while(N!=0):
    for i in range (n):
        val=N//currency[i]
        if val==0:
            continue
        if val!=0:
            templst=[currency[i]]*val
            N=N%currency[i]
        flst=flst+templst
        templst=[]
print(flst)


currency = [2000, 500, 200, 100, 50, 20, 10, 5, 2, 1]
N = int(input("Enter amount: "))
flst = []
for c in currency:
    count = N // c
    if count > 0:
        flst.extend([c] * count)
        N %= c
print(flst)