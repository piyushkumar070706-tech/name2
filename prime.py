n = int(input("Enter a number:"))
s = 1
for i in range(1,n):
    if(n%i == 0):
        s += 1
if s==2:
    print(f" {n} is a prime number")
else:
    print(f" {n} is not a prime number")