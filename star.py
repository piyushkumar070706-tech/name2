n = int(input("Enter a number: "))

for i in range(1,n+1):
    if i==1:
        print("*"*n, end="")
        print("")
    elif i==n:
        print("*"*n, end="")


        print("")
    else:
        print("*"+" "*(n-2)+ "*", end="")
        print("")
    


    



