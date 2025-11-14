import turtle
a=turtle.Screen()
a.bgcolor("Red")
a.title("Spiral Pattern")
b=turtle.Turtle()
s=0
while True:
    for i in range(4):
        b.fd(s+1)
        b.left(90)
        s=s-5
    s=s+1
turtle.done()
