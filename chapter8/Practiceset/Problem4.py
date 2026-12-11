def pattern(n):
    if(n==0):#base_case
        return
    print("*" *n)
    pattern(n-1)


pattern(3)