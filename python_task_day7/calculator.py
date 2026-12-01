def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    try:
           return a/b
    except ZeroDivisionError:
        return "number cannot be divided by 0"

def even_or_odd(a):
    if a%2==0:
        return "even"
    else:
        return "odd"


def reverse_string(text):
    return text[::-1]


def format_name(name):
    return name.strip().title()


    