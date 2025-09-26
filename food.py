from turtle import Turtle 
import random
class Food (Turtle):
    def __init__(self) :
        super().__init__() 
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5) # to reduce the size of the turtle by 50%
        self.color("blue")
        self.speed("fastest")  # to make the food appear instantly
        self.goto(x = random.randint(-280,280) , y = random.randint(-280,280))  

    def refresh(self) :
        x = random.randint(-280,280)
        y = random.randint(-280,280)
        self.goto(x,y)