table=int(input("enter the table number to get print"))
row=int(input("enter the number of rows you want to print"))
for x in range(1,row+1):
    print(x,"*",table,"=",x*table)