from turtle import Turtle
import random
import time


class Ball(Turtle):
    def __init__(self, score):
        super().__init__()
        self.score = score
        self.shape("circle")
        self.color("#B8860B", "#FFD700")
        self.penup()
        self.shapesize(0.8)
        self.goto(0, -167)
        self.direction()
        self.speed(0)
        self.speed_ = 4


    def direction(self):
        self.angle = random.randint(5,175)
        self.setheading(self.angle)

    def reset(self):
        time.sleep(0.5)
        self.goto(0, -167)
        self.direction()


    def ball_move(self):
        self.f_angle = self.heading()

        self.forward(self.speed_)
        if self.ycor() > 110:
            self.setheading(360 - self.f_angle)

        elif self.xcor() > 280 or self.xcor() < -280:
            self.setheading(180-self.f_angle)

        elif self.ycor() < -200:
            self.reset()
            self.score.sub()

    def change_direction(self):
        self.setheading(360-self.f_angle)