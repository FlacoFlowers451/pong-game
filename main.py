from turtle import *
from Paddle import Paddle, PLAYER_COORDINATES, ENEMY_COORDINATES
from time import *
from Ball import Ball
from Scoreboard import Scoreboard
from Field import Field

# Sets up the screen
screen = Screen()
screen.colormode(255)
screen.setup(width=800, height=800)
screen.bgcolor("black")
screen.title("Pong, the Game!")
screen.tracer(0)

game_active = True

def end_game(x, y): #This part ends the game the moment the player clicks on the scren
    global game_active
    game_active = False

# Starting objects of the game
paddle = Paddle(PLAYER_COORDINATES)
enemy_paddle = Paddle(ENEMY_COORDINATES)
ball = Ball()
scoreboard = Scoreboard()
field = Field()

# Player controls
screen.listen()
screen.onkey(paddle.up, "Up")
screen.onkey(paddle.down, "Down")
screen.onclick(end_game)


while game_active:
    screen.update()
    sleep(0.01)
    enemy_paddle.move(ball)
    ball.move(paddle, enemy_paddle)

    # Check if ball has passed a paddle (point scored)
    if ball.xcor() > 380:
        scoreboard.enemy_point()
        ball.reset_game()
    elif ball.xcor() < -380:
        scoreboard.player_point()
        ball.reset_game()