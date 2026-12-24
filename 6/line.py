from turtle import Turtle

class Line:
    def __init__(self):
        self.line = []
        t = Turtle("square")
        t.penup()
        t.color("#FF4D00")
        t.shapesize(stretch_wid=0.5, stretch_len=7)
        t.goto(0,-180)
        self.line.append(t)
        self.boundary_line()

    def boundary_line(self):
        t_line = Turtle()
        t_line.hideturtle()
        t_line.penup()
        t_line.goto(-306, 110)
        t_line.speed(10)
        t_line.color("white")
        for i in range(50):
            t_line.pendown()
            t_line.forward(10)
            t_line.penup()
            t_line.forward(10)

    def right(self):
        if self.line[0].xcor() < 210:
            self.line[0].forward(12)

    def left(self):
        if self.line[0].xcor() > -210:
            self.line[0].backward(12)

