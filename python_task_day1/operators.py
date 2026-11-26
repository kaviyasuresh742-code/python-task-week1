
a = 10
b = 3


print("Arithmetic operators")

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)



print("comparison operators")

print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater Than:", a > b)
print("Less Than:", a < b)
print("Greater Than or Equal:", a >= b)
print("Less Than or Equal:", a <= b)



print("Assignment operators")

x = 10

x += 5
print(x)

x -= 3
print( x)

x *= 2
print( x)

x /= 4
print(x)

x //= 2
print( x)

x %= 3
print( x)

x **= 2
print( x)



print("Logical operators")

y = 5
z = 0

print( y and z)
print(y or z)
print(not z)

print("Membership operators")

data = [10, 20, 30, 40]

print( 10 in data)
print( 50 not in data)


print("Identity operators")

x = [10, 20, 30]
y = x
z = [10, 20, 30]

print( x is y)
print( x is z)




print("Bitwise operators")

m = 5
n = 3

print("AND:", m & n)
print("OR:", m | n)
print("XOR:", m ^ n)
print("NOT:", ~m)
print("Left Shift:", m << 1)
print("Right Shift:", m >> 1)
