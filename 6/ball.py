from turtle import Turtle
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("#FFD700")
        self.penup()
        self.shapesize(0.8)
        self.goto(0,-167)
        self.direction()


    def direction(self):
        self.angle = random.randint(5,175)
        self.setheading(self.angle)

    def move(self):
        self.forward(2)

    def c_direction(self):
        self.c_angle = self.heading()

    def collid_angle(self):
        self.c_angle =
