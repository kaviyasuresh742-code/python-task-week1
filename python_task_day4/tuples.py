#tuple creation
tuple_1=(3,[67,87,3,9],90,"python","java",3)
print(tuple_1)
tuple_1=4,56,23
print(tuple_1)
tuple2=3,
print(tuple2)

#indexing and slicing
print(tuple_1[0])
print(tuple_1[-2])
print(tuple_1[0:3])

#tuple methods
count=tuple_1.count(3)
print(count)
index=tuple_1.index(56)
print(index)

#tuple iteration
tuple1=(45,8.9,"java",True)
for x in tuple1:
    print(x)

i=0
len=len(tuple1)
while i<len:
    print(tuple1[i])
    i+=1


#printing even numbers in tuple:
a=(2,3,5,6,7,8,9)
for i in a:
    if i %2==0:
        print(i)


#converting a list to tuple:
list1=["hello",6.8,4]
tuple1=tuple(list1)
print(tuple1)

#modification in tuple:
tuple_x=(45,"banana","apple",98)
list_x=list(tuple_x)
print(list_x)
list_x[0]=56
tuple_x=tuple(list_x)
print(tuple_x)