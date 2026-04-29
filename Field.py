from turtle import Turtle

class Field(Turtle):
    # Draws the field line in the middle, and makes visible the border of the game

    def __init__(self):
        super().__init__()
        self.color("yellow")
        self.penup()
        self.hideturtle()
        self.speed(0)
        self.draw_middle_line()
        self.draw_borders()

    def draw_middle_line(self):

        self.goto(0, 250)
        self.pendown()
        for _ in range(13):
            self.goto(0, self.ycor() - 20)
            self.penup()
            self.goto(0, self.ycor() - 20)
            self.pendown()
        self.penup()

    def draw_borders(self):

        self.goto(-400, 250)
        self.pendown()
        self.goto(400, 250)
        self.penup()
        self.goto(-400, -250)
        self.pendown()
        self.goto(400, -250)
        self.penup()