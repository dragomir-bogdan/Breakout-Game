from turtle import Turtle
import random
brick_colors = [
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "indigo",
    "violet",
    "pink",
    "cyan",
    "magenta",
    "gold",
    "silver",
    "brown",
    "turquoise",
    "lime"
]

class Brick(Turtle):

    def __init__(self,coordonates):
        super().__init__()
        self.shape("square")
        self.color(random.choice(brick_colors))
        self.shapesize(stretch_wid=1,stretch_len=5)
        self.penup()
        self.goto(coordonates)



class BrickManager:
    def __init__(self):
        self.bricks = []

    def start_level(self, level):
        x = -445
        y = 270
        for i in range(level):
            for j in range(9):
                self.bricks.append(Brick((x, y)))
                x += 110
            x = -445
            y -= 30
    def remove_brick(self,brick):
        self.bricks.remove(brick)
        brick.clear()
        brick.hideturtle()

    def reset(self):
        for brick in self.bricks:
            brick.clear()
            brick.hideturtle()
            self.bricks.remove(brick)





