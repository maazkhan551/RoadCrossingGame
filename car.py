from turtle import Turtle
import random
colors = ['blue','brown','white','purple','red','green']
class Car(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("gray")
        self.penup()
        self.left(90)
        self.goto(0, -280)
        self.y = 20
        self.time_move = 0.5
    def up(self):
        self.goto( 0,self.ycor()+self.y)
    def refresh(self):
        self.goto(0,-280)
        self.time_move *= 0.9

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.color("gray")
        self.penup()
        self.hideturtle()
        self.level = 0
    def game_level(self):
        self.clear()
        self.goto(-250,260)
        self.write(f"Level: {self.level}",align='center',font=('Arial',16,'bold'))
    def inc(self):
        self.level += 1
    def game_end(self):
        self.goto(0,0)
        self.write(f"Game Over, your Level: {self.level}", align='center', font=('Arial', 20, 'bold'))


class Crossing_cars:
    def __init__(self):
        self.y = 20
        self.all_cars = []
    def create(self):
        chance = random.randint(1,6)
        if chance == 1:
             segm = Turtle()
             segm.color(random.choice(colors))
             segm.shape("square")
             segm.turtlesize(stretch_len=2,stretch_wid=1)
             segm.penup()
             segm.goto(280,random.randint(-240,240))
             segm.setheading(180)
             self.all_cars.append(segm)
    def move(self):
        for car in self.all_cars:
         car.forward(5)

