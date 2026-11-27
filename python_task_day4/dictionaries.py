#dictionary creation
dict1={1:"python",2:"java",3:"csharp",4:"django",5:"numpy"}
print(dict1)
print(dict1.keys())
print(dict1.values())
print(dict1.items())
dict2=dict1.copy()
print(dict2)
print(dict2.clear())
dict1[1]="html"
print(dict1)
print(dict1.pop(1))
dict1.update({6:"cybersecurity"})
print(dict1)
print(dict1.popitem())



print(dict1[2])
#print(dict1[6])
print(dict1.get("python"))


#student grade tracker
student={}
total=int(input("enter the total number of students"))
for x in range(total):
    name=input("enter the name of student")
    mark=int(input("enter the marks of students"))
    student[name]=mark
print(student)
for name,mark in student.items():
    if mark>=90:
        grade="A"
    elif mark>=80:
            grade="B"
    elif mark>=70:
            grade="C"
    elif mark>=60:
            grade="D"
    else:
            grade="E"
    print(name,mark,grade)



#frequency counter using dictionary
sentence=input("enter the sentence")
sentence=sentence.lower()
words=sentence.split()
print(sentence)
frequency={}
for word in words:
  if word in frequency:
    frequency[word]+=1
  else:
    frequency[word]=1
print(frequency)