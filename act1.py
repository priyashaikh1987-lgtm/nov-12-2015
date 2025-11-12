import turtle
turtle.Screen().bgcolor("orange")
turtle.Screen().setup(1000,1000)
polygon = turtle.Turtle()
size = 10
length = 70
angle = 360/size
for i in range(size):
    polygon.forward(length)
    polygon.right(angle)
turtle.done()