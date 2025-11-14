import turtle
turtle.Screen().bgcolor("yellow")
turtle.Screen().setup(12,25)
a=turtle.Turtle()
n=int(input("Enter the number of sides: "))
sl=float(input("Enter the side length: "))
ang=360/n
for i in range(n):
    a.forward(sl)
    a.right(ang)
turtle.done()


