from turtle import Turtle

ENEMY_COORDINATES = (-320, 0)
PLAYER_COORDINATES = (320, 0)

class Paddle(Turtle):
 # Starts the paddle object
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=5, stretch_len=1)  # 100x20 pixels
        self.is_moving_up = True
        self.is_moving_down = False
        self.goto(position)

    def move(self, ball):
        # This part is about the Enemy Paddle.
        #It tracks the ball when is on the enemy sides, so the game dont get that easy
        #It keeps going up and down so the game dont get super difficult, creating a margin of error for the paddle

        if ball.xcor() < 0:
            # Actively track the ball within field boundaries
            if self.ycor() < ball.ycor() and self.ycor() < 200:
                self.sety(self.ycor() + 1.5)
            if self.ycor() > ball.ycor() and self.ycor() > -200:
                self.sety(self.ycor() - 1.5)
        else:
            # Bounce between top and bottom when ball is away
            if self.ycor() > 200:
                self.is_moving_up = False
                self.is_moving_down = True
            if self.ycor() < -200:
                self.is_moving_down = False
                self.is_moving_up = True

            if self.is_moving_up:
                self.sety(self.ycor() + 3)
            if self.is_moving_down:
                self.sety(self.ycor() - 3)

    # The next two are the controls of the player.
    def up(self):

        if self.ycor() < 200:
            self.sety(self.ycor() + 50)

    def down(self):

        if self.ycor() > -200:
            self.sety(self.ycor() - 50)