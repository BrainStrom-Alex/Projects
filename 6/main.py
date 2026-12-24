from turtle import Screen
from blocks import Block
from line import Line
from ball import Ball
from score import Score


screen = Screen()
screen.setup(width=632, height=420)
screen.bgcolor("#101827")
screen.listen()

block = Block()
line = Line()

score = Score()
ball = Ball(score)


screen.onkeypress(line.right, "Right")
screen.onkeypress(line.left, "Left")


game_on = True
while game_on:
    ball.ball_move()

    if (abs(ball.xcor() - line.line[0].xcor()) < 65
            and -175 < ball.ycor() < -155
            and ball.heading() > 180):
        ball.change_direction()


    for blo in block.block1 + block.block2:
        if ball.distance(blo) < 25:
            ball.change_direction()
            if blo in block.block1:
                blo.hideturtle()
                block.block1.remove(blo)
            else:
                blo.hideturtle()
                block.block2.remove(blo)


    if len(block.block1 + block.block2) == 0:
        game_on = False

    elif score.score == 0:
        game_on = False




screen.exitonclick()