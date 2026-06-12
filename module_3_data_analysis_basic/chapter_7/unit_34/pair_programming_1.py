import turtle
colors=['red','yellow','blue','orange','green','red']
aiden=turtle.Turtle()
turtle.bgcolor('black')
for i in range(36):
    aiden.color(colors[i%len(colors)])
    aiden.forward(100)
    aiden.left(60)
    aiden.right(10)
aiden.penup()
aiden.color('white')
for i in range(36):
    aiden.forward(220)
    aiden.pendown()
    aiden.circle(5)
    aiden.penup()
    aiden.backward(220)
    aiden.right(10)
aiden.hideturtle()