def fibonacci(number):
    a=0
    b=1
    for x in range(number):
        print (a,end="")
        c=a+b
        a=b
        b=c
        
    




data=int(input("enter the number of fibonacci numbers needed"))
fibonacci(data)
