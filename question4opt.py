N=int(input("N= "))
M=int(input("M= "))
if M>N:
    print(M)
else:
    if N%M==0:
        if N-M==0:
            print(N+M)
        else:
            print(N-M)
    else:
        chng=N%M
        val=N-chng
        if val<1:
            pchng=M-chng
            print(M+pchng)
        else:
            print(val)
        


if M == 0:
    print("Divisor cannot be zero")
elif M > N:
    print(M)
elif N % M == 0:
    print(N + M)
else:
    lower = (N // M) * M
    upper = ((N // M) + 1) * M
    if abs(N - lower) <= abs(N - upper):
        print(lower)
    else:
        print(upper)