from turtle import Turtle , Screen
from Snake import Snake
from food import Food
from scoreboard import scoreboard
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)  # Turn off the screen updates for performance

snake = Snake()
food = Food()
scoreboard = scoreboard()  

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    # Detect collision with food
    if snake.head.distance(food) < 15:  # If the snake's head is close to the food
        food.refresh()  
        snake.extend()  # Extend the snake
        scoreboard.increase_score()  # Increase the score

    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290 :
        # game_is_on = False
        scoreboard.reset()
        snake.reset()
        # scoreboard.game_over()

    for segment  in snake.segments :
        if snake.head.distance(segment) < 10 and segment != snake.head :
            # game_is_on = False
            scoreboard.reset()
            snake.reset()
            # scoreboard.game_over()


screen.exitonclick()