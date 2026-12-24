from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 5
        self.color("white")
        self.penup()
        self.hideturtle()
        self.score_show()

    def score_show(self):
        self.clear()
        self.goto(0, 150)
        self.write(f"Chance Remaining: {self.score}", font=("Arial", 20, "bold"))

    def sub(self):
        self.score -= 1
        self.score_show()