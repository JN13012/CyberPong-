import turtle
win = turtle.Screen()
win.title("CyberPong")
win.bgcolor("#0b0c2a")
win.setup(width=1000, height=700)
win.tracer(0)

leftplayer = turtle.Turtle()
leftplayer.speed(0)
leftplayer.shape("square")
leftplayer.color("cyan")
leftplayer.shapesize(stretch_wid=5, stretch_len=1)
leftplayer.penup()
leftplayer.goto(-350, 0)

rightplayer = turtle.Turtle()
rightplayer.speed(0)
rightplayer.shape("square")
rightplayer.color("magenta")
rightplayer.shapesize(stretch_wid=5, stretch_len=1)
rightplayer.penup()
rightplayer.goto(350, 0)

def moveLP(y):
    if y > 300:
        y = 300
    if y < -300:
        y = -300
    leftplayer.sety(y)

def moveRP(y):
    if y > 300:
        y =300
    if y < -300:
        y = -300
    rightplayer.sety(y)

win.onscreenclick(lambda x, y: moveLP(y), btn=1)
win.onscreenclick(lambda x, y: moveRP(y), btn=3)

balle = turtle.Turtle()
balle.speed(0)
balle.shape("circle")
balle.color("lime")
balle.penup()
balle.goto(0, 0)
balle.dx = 0.1
balle.dy = 0.1

while True:
    win.update()

    balle.setx(balle.xcor() + balle.dx)
    balle.sety(balle.ycor() + balle.dy)
    
    if (balle.xcor() > 340 and balle.xcor() < 350) and \
    (balle.ycor() < rightplayer.ycor() + 50 and balle.ycor() > rightplayer.ycor() - 50):
        balle.setx(340)
        balle.dx = -balle.dx
        accelerate_ball()
    
    if (-350 < balle.xcor() < -340) and \
    (leftplayer.ycor() - 50 < balle.ycor() < leftplayer.ycor() + 50):
        balle.setx(-340)
        balle.dx = -balle.dx
        accelerate_ball()
    
    if balle.ycor() > 340:
        balle.sety(340)
        balle.dy = -balle.dy
        accelerate_ball()
    
    if balle.ycor() < -340:
        balle.sety(-340)
        balle.dy = -balle.dy
        accelerate_ball()
  



