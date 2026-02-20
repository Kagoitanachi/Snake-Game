from turtle import Turtle
import random
colors = ["red", "yellow", "green", "blue", "purple", "white", "orange"]


class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.shapesize(stretch_len=1.2,
                       stretch_wid=1.2)  # this will take the shape of 20 (normal piece of turtle is 20)
        # and will multiply it by 0.7, so it will be smaller than 20 ( in this case smaller than the body of the snake)
        self.speed("fastest")  # the speed of the appearance of the food on the screen
        self.refresh()  # we call the refresh function, so we can refresh our food

    def refresh(self):
        self.color(random.choice(colors))
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)