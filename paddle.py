from turtle import Turtle

class Paddle(Turtle):

    def __init__(self,coordonates):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1,stretch_len=5)
        self.penup()
        self.goto(coordonates)

    def go_right(self):
        if self.xcor()<440:
            new_x=self.xcor()+20
            self.goto(new_x,self.ycor())

    def go_left(self):
        if self.xcor()>-440:
            new_x=self.xcor()-20
            self.goto(new_x,self.ycor())
