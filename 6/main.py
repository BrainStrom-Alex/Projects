from turtle import Screen
from blocks import Block
from line import Line
from ball import Ball


screen = Screen()
screen.setup(width=632, height=420)
screen.bgcolor("#101827")
screen.listen()

block = Block()
line = Line()
ball = Ball()

screen.onkeypress(line.right, "Right")
screen.onkeypress(line.left, "Left")

while True:
    ball.move()
    for seg in block.block1 + block.block2:
        if ball.distance(seg) < 20:
            ball.setheading(90)



screen.exitonclick()