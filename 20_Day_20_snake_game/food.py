from turtle import Screen, Turtle
import random

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("#3D0131")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        
    def create_food(self):
        x = random.randrange(-280, 280, 20)
        y = random.randrange(-280, 270, 20)
        self.goto(x, y)
    
    def colision(self):
        self.xcor()
        self.ycor()
        