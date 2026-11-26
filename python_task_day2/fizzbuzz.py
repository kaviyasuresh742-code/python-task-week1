data =int(input("enter the number upto which you want to print fizzbuzz"))
for x in range(1,data+1):
    if x%3==0 and x%5==0 :
        print("fizz")
    elif x%5==0:
        print("buzz")
    elif x%3==0 :
        print("fizzbuzz")
    else:
        print(x)