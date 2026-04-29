from turtle import Turtle

class Scoreboard(Turtle):
    #Shows the score of the players

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.score = 0
        self.enemy_score = 0
        self.update_score()

    def update_score(self):
       #clear and redraw the score each instance
        self.clear()
        self.goto(-100, 290)
        self.write(self.enemy_score, align="center", font=("Courier", 80, "normal"))
        self.goto(100, 290)
        self.write(self.score, align="center", font=("Courier", 80, "normal"))

    def player_point(self):
        #increments the player's points
        self.score += 1
        self.update_score()

    def enemy_point(self):
       # increments the enemy's points
        self.enemy_score += 1
        self.update_score()