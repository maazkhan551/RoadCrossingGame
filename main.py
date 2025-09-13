from turtle import Screen
from car import Car,Crossing_cars,Scoreboard
import time
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("road crossing game")
screen.tracer(0)
car = Car()
scoreboard = Scoreboard()
crossing_cars = Crossing_cars()
screen.listen()
screen.onkey(car.up, "Up")
is_game_on = True
while is_game_on:
    screen.update()
    time.sleep(0.1)
    crossing_cars.create()
    crossing_cars.move()
    y = car.ycor()
    scoreboard.game_level()
    if y == 280:
        car.refresh()
        scoreboard.inc()
    for Car_car in crossing_cars.all_cars:
        if car.distance(Car_car) < 20:
            scoreboard.game_end()
            is_game_on = False

screen.exitonclick()

