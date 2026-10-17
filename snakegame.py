import random
import time
import turtle

WIDTH = 600
HEIGHT = 600
DELAY = 0.08


class SnakeGame:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Snake Game")
        self.screen.bgcolor("black")
        self.screen.setup(width=WIDTH, height=HEIGHT)
        self.screen.tracer(0)

        self.score = 0
        self.high_score = 0
        self.running = True

        self.head = turtle.Turtle()
        self.head.shape("square")
        self.head.color("green")
        self.head.penup()
        self.head.goto(0, 0)
        self.head.direction = "right"

        self.food = turtle.Turtle()
        self.food.shape("circle")
        self.food.color("red")
        self.food.penup()
        self.food.speed(0)
        self.place_food()

        self.segments = []
        self.scoreboard = turtle.Turtle()
        self.scoreboard.speed(0)
        self.scoreboard.shape("square")
        self.scoreboard.color("white")
        self.scoreboard.penup()
        self.scoreboard.hideturtle()
        self.scoreboard.goto(0, 260)
        self.update_scoreboard()

        self.screen.listen()
        self.screen.onkeypress(lambda: self.change_direction("up"), "Up")
        self.screen.onkeypress(lambda: self.change_direction("down"), "Down")
        self.screen.onkeypress(lambda: self.change_direction("left"), "Left")
        self.screen.onkeypress(lambda: self.change_direction("right"), "Right")
        self.screen.onkeypress(lambda: self.change_direction("up"), "w")
        self.screen.onkeypress(lambda: self.change_direction("down"), "s")
        self.screen.onkeypress(lambda: self.change_direction("left"), "a")
        self.screen.onkeypress(lambda: self.change_direction("right"), "d")

    def place_food(self):
        x = random.randint(-28, 28) * 10
        y = random.randint(-28, 28) * 10
        self.food.goto(x, y)

    def update_scoreboard(self):
        self.scoreboard.clear()
        self.scoreboard.write(
            f"Score: {self.score}   High Score: {self.high_score}",
            align="center",
            font=("Arial", 18, "normal"),
        )

    def change_direction(self, new_direction):
        opposites = {
            "up": "down",
            "down": "up",
            "left": "right",
            "right": "left",
        }

        if new_direction != opposites.get(self.head.direction, ""):
            self.head.direction = new_direction

    def move(self):
        if self.head.direction == "up":
            y = self.head.ycor()
            self.head.sety(y + 10)
        elif self.head.direction == "down":
            y = self.head.ycor()
            self.head.sety(y - 10)
        elif self.head.direction == "left":
            x = self.head.xcor()
            self.head.setx(x - 10)
        elif self.head.direction == "right":
            x = self.head.xcor()
            self.head.setx(x + 10)

        self.check_border_collision()
        self.check_food_collision()
        self.check_self_collision()

        for index in range(len(self.segments) - 1, 0, -1):
            x = self.segments[index - 1].xcor()
            y = self.segments[index - 1].ycor()
            self.segments[index].goto(x, y)

        if self.segments:
            self.segments[0].goto(self.head.xcor(), self.head.ycor())

    def check_border_collision(self):
        if abs(self.head.xcor()) > 290 or abs(self.head.ycor()) > 290:
            self.game_over()

    def check_food_collision(self):
        if self.head.distance(self.food) < 10:
            self.score += 1
            if self.score > self.high_score:
                self.high_score = self.score
            self.update_scoreboard()
            self.grow_snake()
            self.place_food()

    def check_self_collision(self):
        for segment in self.segments:
            if segment.distance(self.head) < 10:
                self.game_over()

    def grow_snake(self):
        segment = turtle.Turtle()
        segment.shape("square")
        segment.color("green")
        segment.penup()
        segment.speed(0)
        self.segments.append(segment)

    def game_over(self):
        self.running = False
        self.scoreboard.goto(0, 0)
        self.scoreboard.write(
            "Game Over",
            align="center",
            font=("Arial", 22, "normal"),
        )
        self.screen.update()

    def run(self):
        while self.running:
            self.move()
            self.screen.update()
            time.sleep(DELAY)


if __name__ == "__main__":
    game = SnakeGame()
    game.run()
