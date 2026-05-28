

from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 24, "normal")
with open("data.txt","r") as fold:
    fold_text = fold.read()
    print(fold_text)

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_display = int(fold_text)
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score: {self.score}, High-Score: {self.high_display}", align=ALIGNMENT, font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align=ALIGNMENT, font=FONT)
        if self.score > self.high_display:
            self.high_display = self.score
            with open("data.txt","w") as fol:
                fol.write(str(self.high_display))


    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_scoreboard()


