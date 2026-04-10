from turtle import*
import random
from time import*
colormode(255)
pen=Turtle()
pen.speed(0)
pen.hideturtle()
screen=Screen()
screen.bgcolor('black')
screen.setup(width=700, height=700)
def circle():
    pen.up()
    pen.goto(random.randint(-300,300),random.randint(-300,300))
    r=random.randint(0,255)
    g=random.randint(0,255)
    b=random.randint(0,255)
    pen.color( (r,g,b))
    pen.down()
    radius=random.randint(30,150)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()
delay=1
for i in range(100):
    circle()
    sleep(delay)
    pen.clear()
    delay=max(0.1,delay-0.05)
done()