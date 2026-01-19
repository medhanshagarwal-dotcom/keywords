n=int(input("Enter a number: "))

for i in range(n):
    n-=1
    if n==5:
        continue
    print("The current countdown is ", n)
print("bye bye")