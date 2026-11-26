#calculator
print(" operations:" \
"1.addition" \
"2.subtraction" \
"3.multiplication" \
"4.division" \
"5.power" \
"6.modulus")
operation=int(input("enter the operation number"))
number1=int(input("enter the first number"))
number2=int(input("enter the first number"))
match operation:
 case 1:
  print(number1+number2)
 case 2:
  print(number1-number2)
 case 3:
  print(number1*number2) 
 case 4:
  print(number1/number2)
 case 5:
  print(number1//number2)
 case 6:
  print(number1**number2)
