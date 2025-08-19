from turtle import Screen, Terminator
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
from brick import BrickManager

COORDONATES = (0, -325)
game_is_on = False
LEVEL = 1

screen = Screen()
screen.bgcolor("black")
screen.setup(width=1000, height=700)
screen.title("Breakout Game")
screen.tracer(0)

first_paddle = Paddle(COORDONATES)
ball = Ball(COORDONATES)
scoreboard = Scoreboard()
manager = BrickManager()

screen.listen()
screen.onkeypress(first_paddle.go_right, "Right")
screen.onkeypress(first_paddle.go_left, "Left")

def start_game():
    global LEVEL, game_is_on
    if game_is_on or LEVEL == 4:
        return
    game_is_on = True
    manager.start_level(LEVEL)  # spawn bricks for current level

screen.onkeypress(start_game, "Up")

def game_loop():
    global game_is_on, LEVEL
    try:
        if game_is_on:
            ball.move()  # move the ball each loop

            # Bounce off the side walls
            if ball.xcor() > 480 or ball.xcor() < -480:
                ball.bounce_x()

            # Bounce from paddle with offset effect
            if ball.distance(first_paddle) < 50 and ball.ycor() < -250 and ball.can_bounce:
                offset = ball.xcor() - first_paddle.xcor()
                ball.x_move = 15 * (offset / 50)  # adjust X speed based on hit position
                ball.bounce_y()  # invert Y direction
                ball.can_bounce = False

            # Bounce off top wall
            if ball.ycor() > 330:
                ball.bounce_y()
            # Ball fell below paddle
            if ball.ycor() < -480:
                game_is_on = False
                scoreboard.reset_score()
                ball.bounce_y()  # optional: bounce before reset

            bricks_to_remove = []

            # Check collision with bricks
            for brick in manager.bricks:
                if abs(ball.xcor() - brick.xcor()) < 55 and abs(ball.ycor() - brick.ycor()) < 15:
                    ball.bounce_y()  # always bounce vertically on brick hit
                    scoreboard.point()
                    bricks_to_remove.append(brick)

            # Remove hit bricks
            for brick in bricks_to_remove:
                manager.remove_brick(brick)

            # Level complete
            if not manager.bricks:
                LEVEL += 1
                game_is_on = False

        elif LEVEL == 4:
            scoreboard.won()
        else:
            # Reset ball and bricks when game not running
            ball.reset_position(first_paddle.xcor(), first_paddle.ycor())
            manager.reset()

        screen.update()
        screen.ontimer(game_loop, 35)

    except Terminator:
        print("Closing the game.")

game_loop()
screen.mainloop()
