data=int(input("enter the numer of rows to print pyramid"))
for i in range(1,data+1):
    
    for j in range(1,i+1):
        print(j,end="")
    for k in range(data-i):
            print("",end="")
    print()