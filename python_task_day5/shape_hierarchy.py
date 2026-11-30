class shapes:
    def square(self,side):
           area=side*side
           print("area of a square is",area)
    def rectangle(self,length,breadth):
           area=length*breadth
           print("area of rectangle is",area)
    def triangle(self,base,height):
           area=1/2*base*height
           print("area of triangle",area)
    def circle(self,radius):
           area=22/7*radius*radius
           print("area of circle:",area)

print("1.square","2.rectangle","3.triangle","4.circle")
name=int(input("for what shape you are going to calculate area"))
if name==1:
      side=int(input("enter the side of square"))
      shape=shapes()
      shape.square(side)
elif name==2:
      length=int(input("enter the length of rectangle"))
      breadth=int(input("enter the breadth of rectangle"))
      shape=shapes()
      shape.rectangle(length,breadth)
elif name==3:
      base=int(input("enter the base of triangle"))
      height=int(input("enter the height of triangle"))
      shape=shapes()
      shape.triangle(base,height)
elif name==4:
      side=int(input("enter the radius of circle"))
      shape=shapes()
      shape.circle(side)
else:
      print("invalid choice")