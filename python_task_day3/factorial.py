
def factorial (number):
    if number==0 or number==1:
        return 1
    elif number>=2:
        return number*factorial(number-1)
    else:
        return "not a valid number"


number=int(input("enter the number to find factorial"))
result=factorial(number)
print("result is =",result)
