


print("1.string ",
      "2.float",
     " 3.integer ",
     "4.boolean"
     )

n=int(input("enter the data type from which you want to"))


#string

if n==1:
 value=input("enter the input")
 print(
     " 1.string to bool")
 data=int(input("enter the data type to be converted"))
 if data==1:
  print(bool(value))
 
 else:
  print("data conversion is not valid")


#float


if n==2:
 value=float(input("enter the input"))
 print(" 1.float to integer",
      "2.float to boolean")
 data=int(input("type the value to which the data you wanted to be converted"))
 if data==1:
  print(int(value))
 elif data==2:
  print(bool(value))

 else:
  print("data conversion is not valid")


#integer


if n==3:
 value=int(input("enter the input"))
 print(" 1.integer to float",
      "2.integer to boolean")
 data=int(input("type the value to which the data you wanted to be converted"))
 if data==1:
  print(float(value))

 elif data==2:
  print(bool(value))
 else:
  print("data conversion is not valid")


#boolean



if n==4:
 value=input("enter the input")
 print(" 1.boolean to float",
      "2.boolean to integer",
      "3.boolean to string")
 data=int(input("type the value to"))
 if data==1:
  print(float(value))

 elif data==2:
  print(int(value))
 elif data==3:
  print(str(value))
 else:
  print("data conversion is not valid")