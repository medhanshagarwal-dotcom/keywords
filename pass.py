n=int(input("Enter a range: "))

for i in range(n+1):
    if i%5==0:
        print("buzz")
    elif i%20==0:
        print("twist")
    elif i%2==0:
        pass
    elif i%3==0:
        print("fizz")
    else:
        print(i)
