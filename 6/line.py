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

    def right(self):
        if self.line[0].xcor() < 210:
            self.line[0].forward(12)

    def left(self):
        if self.line[0].xcor() > -210:
            self.line[0].backward(12)

