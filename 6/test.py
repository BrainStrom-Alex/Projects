from turtle import Turtle, Screen

screen = Screen()
screen.setup(width=600, height=400)

turtle = Turtle("square")
for i in range(100):
    turtle.backward(10)

screen.exitonclick()