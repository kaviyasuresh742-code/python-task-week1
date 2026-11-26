string1=input("enter the text to reverse")
count=int(input("enter the number of characters in the string"))
n=count-1
while n>=0:
    print(string1[n],end="")
    n=n-1
string2=input("enter the text to reverse")
reverse_text=""
for char in string2:
    reverse_text=char+reverse_text
print(reverse_text)