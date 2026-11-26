def celcius_to_fahrenheit(temp):
    return (temp * 9/5) + 32

def fahrenheit_to_celcius(temp):
    return (temp - 32) * 5/9


def celcius_to_kelvin(temp):


    return temp + 273.15

def kelvin_to_celcius(temp):

    return temp - 273.15


        













print("1.celcius to fahrenheit")
print("2.fahrenheit to celcius")
print("3.celcius to kelvin")
print("4.kelvin to celcius")
choice=int(input("enter the number of your choice"))
if choice==1:
        celcius=int(input("enter the celcius value "))
        fahrenheit=celcius_to_fahrenheit(celcius)
        print("the fahrenheit value is",fahrenheit)
elif choice==2:
        fahrenheit=int(input("enter the fahrenheit value "))
        celcius=fahrenheit_to_celcius(fahrenheit)
        print("the celcius value is",celcius)
elif choice==3:
        celcius=int(input("enter the celcius value "))
        kelvin=celcius_to_kelvin(celcius)
        print("the kelvin value is",kelvin)
elif choice==4:
        kelvin=int(input("enter the kelvin value "))
        celcius=kelvin_to_celcius(kelvin)
        print("the celcius value is",celcius)
else:
        print("invalid conversion")