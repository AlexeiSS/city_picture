from turtle import *
pensize(2)

def cir(x,y,r,c)
    penup()
    goto(x,y)
    pendown()
    color(c)
    begin_fill()
    circle(r)
    end_fill(c)
    
cir(0,0,60,'black')
cir(100,100,20,'red')
cir(-100,100,30,'blue')
cir(-100,-100,30,'green')
cir(100,-100,80,'yellow')