set1={4,6,8.9,"python"}
print("set1",set1)
set2={3,3,5,6}
print(set2)

#empty set:
set3=set()
print(set3)

#set_constructor:
set3=set([10,30,78])
print(set3)

#set operations:
A={4,6,7,9}
B={5,7,8,3}
print(A|B)
print(A&B)
print(A-B)
print(A^B)


#set methods:
set4={5,7,9,6,2}
print(set4)
set4.add(8)
print(set4)
set4.update([4,7])
print(set4)
set5={12,56,78}
set4.union(set5)
print(set4)
set4.intersection(set5)
print(set4)
set4.difference(set5)
print(set4)
set4.symmetric_difference(set5)
print(set4)
set4.update([12,76])
set4.issubset(set5)
print(set4)
set4.issuperset
print(set4)


#looping through sets:
set_x={"chennai","bangalore","hyderabad"}
for x in set_x:
    print(x)



#task _set
#remove duplicates using set
list1=["transformer","AI","ML","ML","transfromers"]
set_1=set(list1)
print(set_1)
lsit1=list(set_1)
print(list1)