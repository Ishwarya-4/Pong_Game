from turtle import Turtle

class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.r_score = 0
        self.l_score = 0
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0, 270)


    def display_score(self):
        self.clear()
        self.write(f"{self.l_score}   Score   {self.r_score}", align='center', font=('Calibri', 16, 'bold'))
