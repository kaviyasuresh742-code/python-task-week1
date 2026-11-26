data=int(input("enter the number to check whether it is prime or not"))
if  data<=1 :
    print("not a prime")
      
else:
    for i in range(2,data):
        if data%i==0:
            print(" not a prime number")
            break
                       


        else:
            print("prime number")
            break
    