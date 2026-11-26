def palindrome(text):
    reverse=""
    for x in text:
     reverse=x+reverse
    print(reverse)
    if text==reverse:
       print("it is a palindrome")
    else:
       print("it isn ot a palindrome")




data=input("enter the text to check for palindrome")
palindrome(data)
