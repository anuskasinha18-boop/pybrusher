def mult(n):
    for i in range (1,n+1):
        print(f"{n} X {i}={n*i}")

n=int(input("Enter a number for which you want to print the multiplication table:"))
mult(n)