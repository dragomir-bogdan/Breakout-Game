from turtle import Turtle

class Ball(Turtle):

    def __init__(self,coordonates):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=1)
        self.penup()
        self.y_start=coordonates[1] + 30
        self.x_start=coordonates[0]
        self.goto(self.x_start, self.y_start)
        self.x_move=15
        self.y_move=15
        self.can_bounce = True

    def move(self):
        new_x=self.xcor() + self.x_move
        new_y=self.ycor() + self.y_move
        self.goto(new_x,new_y)
        if not self.can_bounce and self.ycor() < -200:
            self.can_bounce = True

    def bounce_y(self):
        self.y_move*=-1

    def bounce_x(self):
        self.x_move*=-1

    def reset_position(self,new_x,new_y):
        self.goto(new_x, new_y+50)
        self.bounce_y()

    def add_y(self):
        self.goto(self.xcor(), self.ycor()+15)

    def bounce_from_paddle(self, paddle):
        # Calculate the difference between ball's X position and paddle's X position
        offset = self.xcor() - paddle.xcor()

        # Reverse the Y direction of the ball (bounce vertically)
        self.y_move *= -1

        # Adjust the X movement based on where the ball hit the paddle
        # Hitting the center gives smaller X movement, edges give bigger X movement
        self.x_move = offset / 5


