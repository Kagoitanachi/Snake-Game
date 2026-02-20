from turtle import Turtle

POSITION_OF_THE_SNAKE = [(0, 0), (-20, 0), (-40, 0)]  # we put this like constant (allways in capital letters)
MOVE_DISTANCE = 20  # this is constant for the moving ( reason to use constants is that we can change it easy after that)
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:  # classes in python are written in Pascal ( so first letter must be capital)

    def __init__(self):
        self.snake_body = []  # we create a new body of the snake (for now is empty list but parts of the body will be added)
        self.create_snake()  # here we create the snake
        self.head = self.snake_body[0]  # we create a head of the snake, so we can easily move it in the code

    def create_snake(self):
        for position in POSITION_OF_THE_SNAKE:
            self.add_snake_part(position)

    def add_snake_part(self, position):
        snake = Turtle(shape="square")
        snake.color("White")
        snake.penup()
        snake.goto(position)
        self.snake_body.append(snake)

    def len_of_snake(self):
        self.add_snake_part(self.snake_body[-1].position())  # we take the last part of the snake body[-1] and add new part

    def reset_snake(self):
        for parts in self.snake_body:
            parts.goto(1000, 1000)
        self.snake_body.clear()
        self.create_snake()
        self.head = self.snake_body[0]

    def move(self):
        for body_num in range(len(self.snake_body) - 1, 0, -1):
            new_x = self.snake_body[body_num - 1].xcor()
            new_y = self.snake_body[body_num - 1].ycor()
            self.snake_body[body_num].goto(new_x, new_y)

        self.head.forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)