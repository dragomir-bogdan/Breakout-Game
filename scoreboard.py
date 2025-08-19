from turtle import Turtle


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-470, 290)
        self.write(self.score, align="center", font=("Courier", 30, "normal"))

    def point(self):
        self.score += 1
        self.update_scoreboard()

    def reset_score(self):
        self.score=0
        self.update_scoreboard()

    def won(self):
        self.clear()
        self.goto(0, 0)
        self.write(f"You won!Your score was: {self.score}", align="center", font=("Courier", 30, "normal"))


