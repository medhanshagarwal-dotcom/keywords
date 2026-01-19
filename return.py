n=int(input("Enter a number: "))
pos=0
if n==0:
    print("-1")
else:
    while (n & 1)==0:
        n>>=1
        pos+=1
    print("First set bit position is ", pos)
