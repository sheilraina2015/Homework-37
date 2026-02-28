import turtle
import time
import random

wn = turtle.Screen()
wn.bgcolor("black")
wn.setup(width=800, height=600)
wn.tracer(0)

rect = turtle.Turtle()
rect.shape("square")
rect.shapesize(stretch_wid=2, stretch_len=4)
rect.color("white")
rect.penup()
rect.dx = 2.0
rect.dy = 2.0

ball = turtle.Turtle()
ball.shape("circle")
ball.color("cyan")
ball.penup()
ball.goto(-100, -100)
ball.dx = -2.5
ball.dy = 1.5

colors = [
    "red", "blue", "green", "yellow", "magenta", "cyan", "orange", 
    "purple", "pink", "lime", "gold", "coral", "turquoise", 
    "#FF5733", "#33FF57", "#3357FF", "#F333FF", "#FF3380",
    "#00FFD1", "#ADFF2F", "#FFD700", "#FF1493", "#00BFFF",
    "#8A2BE2", "#5F9EA0", "#FF7F50", "#00FA9A", "#FF6347"
]

while True:
    wn.update()
    
    rect.setx(rect.xcor() + rect.dx)
    rect.sety(rect.ycor() + rect.dy)
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    if abs(rect.xcor()) > 360:
        rect.dx *= -1
        rect.color(random.choice(colors))
    if abs(rect.ycor()) > 280:
        rect.dy *= -1
        rect.color(random.choice(colors))

    if abs(ball.xcor()) > 380:
        ball.dx *= -1
        ball.color(random.choice(colors))
    if abs(ball.ycor()) > 280:
        ball.dy *= -1
        ball.color(random.choice(colors))

    if rect.distance(ball) < 50:
        rect.dx *= -1
        rect.dy *= -1
        ball.dx *= -1
        ball.dy *= -1
        
        rect.color(random.choice(colors))
        ball.color(random.choice(colors))
        
        rect.setx(rect.xcor() + rect.dx * 3)
        ball.setx(ball.xcor() + ball.dx * 3)

    time.sleep(0.01)