from turtle import Turtle


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as file:
            content = file.read().strip()
            if content:
                self.highest_score = int(content)
            else:
                self.highest_score = 0
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.write(f"Score: {self.score}  , Highest Score: {self.highest_score}",  align="center", font=("Arial", 16, "normal") )
        self.hideturtle()

    def reset(self):
        if self.score > self.highest_score:
            self.highest_score = self.score
            with open("data.txt",mode="w") as file:
                file.write(f"{self.highest_score}")
        self.score = 0
        self.clear()
        self.write(f"Score: {self.score} , Highest Score: {self.highest_score}", align="center", font=("Arial", 16, "normal") )
        
    # def game_over(self):
    #     self.goto(0,0)
    #     self.write("GAME OVER", align="center", font=("Arial", 16, "normal") )

    def update_score(self):
        self.score += 1
        self.clear()
        self.write(f"Score: {self.score}  , Highest Score: {self.highest_score}", align="center", font=("Arial", 16, "normal") )