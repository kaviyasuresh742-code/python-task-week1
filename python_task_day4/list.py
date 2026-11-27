#list creation

list1=[1,None,True,67.9,"java"]
print(list1)
print(type(list1))
#list constructor
list=list((2,5,89,"hello"))
print(list)

#indexing and slicing

list1[0]=2
list[1:2]=["hello","numpy"]
print(list1)
print(list1[3])
print(list1[-1])
print(list1[2:4])
print(list1[1:])
print(list[:3])


#check for presence of items:
list_items=[45,"java","python",98]
if "java" in list_items:
    print("yes the above mentioned item exist in the list")

#list methods


list2=list1.copy()
print(list2)
list1.append(5)
list1.insert(2,"python")
list1.extend([2,"javascript"])
list1.remove(2)
list1.pop(2)
list2=[4,6,23,98,100]
list2.sort()
list2.sort(reverse=True)
print(list2)
list2.clear()
print(list2)

#nested list
marks=[[2,3],7,[8,9,3]]
print(marks[0][1])

#iteration:

for i in list1:
    print(i)

i=0
length=len(list1)
while i<length:
    print(list1[i])
    i+=1

#finding the largest number:
list3=[5,87,98,34,23]
largest=list3[0]
for i in list3:
    if i>largest:
        largest=i
print("largest_number",largest)
   
         

   
#sum and average:
list4=[34,87,56,134,89]
len=len(list4)
sum=0
for num in list4:
    sum=num+sum

print(sum)

average=sum/len
print("average is",average)


    



#count occurance in list:
list5=[5,6,3,2,3,2,3,5]
count=0
for num in list5:
    if num==3:
        count=count+1
print(count)

#filter even numbers:
list6=[22,33,45,86,90]
list7=[]
for num in list6:
    if num%2==0:
        list7.append(num)
print(list7)



#list comprehension:
x=["apple","banana","cherry","strawberry"]
print(x)
y=[z for z in x]
print(y)