from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import ScoreBoard

screen  = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("#BEDAF7")
screen.title("Snake Game")
screen.tracer(0)

# create snake
snake = Snake()
food = Food()
food.create_food()
screen.update()
score = ScoreBoard()

# how to move the snake
def move():
    game_is_on = True
    while game_is_on:
        screen.update()
        time.sleep(0.08)
        snake.move_snake()

        # detect collision with food    
        if snake.head.distance(food) < 15:
            print("¡Comida!")
            food.create_food()
            score.keeping_score()
            snake.extend()
        
        # detect collision with wall
        if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 270 or snake.head.ycor() < -290:
            game_is_on = False
            score.game_over()
        
        # detect collision with tail
        for segment in snake.segments[1:]:
            if snake.head.distance(segment) < 10:
                game_is_on = False
                score.game_over()

            



# how to control the snake with keyboard
screen.listen()
screen.onkeypress(snake.move_left, "Left")
screen.onkeypress(snake.move_right, "Right")
screen.onkeypress(snake.move_up, "Up")
screen.onkeypress(snake.move_down, "Down")

move()
create_food = Food()
screen.exitonclick()

# detect collision with food




# create a scoreboard



# detect collision with wall



# detect collision with tail

screen.listen()
screen.exitonclick()