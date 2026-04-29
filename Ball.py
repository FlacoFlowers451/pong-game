from turtle import Turtle
from random import randint

class Ball(Turtle):
     # This here is about the behavior of the ball

    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.color("yellow")
        self.penup()
        self.goto(0, 0)
        self.speed_x = 2.3   # Horizontal velocity
        self.speed_y = 2.3   # Vertical velocity
        self.setheading(randint(0, 360))  # Random initial direction

    def move(self, paddle_r, paddle_l):
        self.color(randint(0, 255), randint(0, 255), randint(0, 255))
        # Move ball based on current velocity
        self.setx(self.xcor() + self.speed_x)
        self.sety(self.ycor() + self.speed_y)

        # Bounce off top and bottom borders
        if self.ycor() > 240 or self.ycor() < -240:
            self.speed_y *= -1

        # Collision with right paddle and accelerates on each hit
        if self.distance(paddle_r) < 50 and self.xcor() > 300 and self.speed_x > 0:
            if abs(self.speed_x) < 3:
                self.speed_x *= -1.05  # Gradual speed increase
            else:
                self.speed_x *= -1

        # Collision with left paddle and accelerates on each hit
        if self.distance(paddle_l) < 50 and self.xcor() < -280 and self.speed_x < 0:
            if abs(self.speed_x) < 3:
                self.speed_x *= -1.05
            else:
                self.speed_x *= -1

    def reset_game(self):
        # sets the ball back to the center after a point
        self.goto(0, 0)
        self.speed_x *= -1