from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game by Petko.")
screen.tracer(0)

snake = Snake()  # we create a snake object from the snake class
food = Food()    # we create the food from the food class
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True

while game_is_on:
    screen.update()  # this will update animation after the screen refresh
    time.sleep(0.1)  # how fast will refresh the screen

    snake.move()

    # Detect if the food is touched by the snake

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.len_of_snake()
        scoreboard.increase_score()

    # detect if the snake hit the walls

    if snake.head.xcor() > 290 or snake.head.xcor() < - 290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        scoreboard.reset_score_board()
        snake.reset_snake()

    # detect if the snake hit it tail

    for snake_body in snake.snake_body[1:]:  # this will see if you hit every part of the body but without the head.
        if snake.head.distance(snake_body) < 10:
            scoreboard.reset_score_board()
            snake.reset_snake()

screen.exitonclick()