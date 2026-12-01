
import calculator
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Check Even or Odd")
print("6. Reverse a String")
print("7. Format a Name")
print("8. Exit")

choice = int(input("Enter your choice: "))

match choice:

    case 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Addition:", calculator.add(a, b))

    case 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Subtraction:", calculator.subtract(a, b))

    case 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Multiplication:", calculator.multiply(a, b))

    case 4:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Division:", calculator.divide(a, b))

    case 5:
        number = int(input("Enter a number: "))
        if calculator.is_even(number):
            print("Even number")
        else:
            print("Odd number")

    case 6:
        text = input("Enter a string: ")
        print("Reversed string:", calculator.reverse_string(text))

    case 7:
        name = input("Enter your name: ")
        print("Formatted name:", calculator.format_name(name))

    case 8:
        print("Exiting program!")

    case _:
        print("Invalid choice!")
