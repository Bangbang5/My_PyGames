import turtle

wn = turtle.Screen()
wn.title("pong game")
wn.bgcolor("black")
wn.setup(width=800 , height = 600)
wn.tracer(0)  #docs

#score
score_a = 0
score_b = 0

#paddle A
paddle_A = turtle.Turtle()
paddle_A.speed(0)
paddle_A.shape('square')
paddle_A.color("white")
paddle_A.shapesize(stretch_wid=5,stretch_len=1)
paddle_A.penup() #docs
paddle_A.goto(-350,0)

#paddle B
paddle_B = turtle.Turtle()
paddle_B.speed(0)
paddle_B.shape('square')
paddle_B.color("white")
paddle_B.shapesize(stretch_wid=5,stretch_len=1)
paddle_B.penup() #docs
paddle_B.goto(350,0)

#Ball
Ball = turtle.Turtle()
Ball.speed(0)
Ball.shape('square')
Ball.color("white")
Ball.penup() #docs
Ball.goto(0,0)
Ball.dx = 0.1
Ball.dy = 0.1

#pen
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write("player A:0 player B:0",align="center",font=("Courier",24,"normal"))

#function
def paddle_A_up():
    y = paddle_A.ycor()
    y += 20
    paddle_A.sety(y)

def paddle_A_down():
    y = paddle_A.ycor()
    y -= 20
    paddle_A.sety(y)

def paddle_B_up():
    y = paddle_B.ycor()
    y += 20
    paddle_B.sety(y)

def paddle_B_down():
    y = paddle_B.ycor()
    y -= 20
    paddle_B.sety(y)
#keyboard binding
wn.listen()
wn.onkeypress(paddle_A_up,"w")
wn.onkeypress(paddle_A_down,"s")
wn.onkeypress(paddle_B_up,"Up")
wn.onkeypress(paddle_B_down,"Down")

#Main game loop
try:
    while True:
        wn.update()

        # MOVE THE BALL
        Ball.setx(Ball.xcor() + Ball.dx)
        Ball.sety(Ball.ycor() + Ball.dy)

        #BORDER CHECKING
        if Ball.ycor() > 290:
            Ball.sety(290)
            Ball.dy *= -1 

        if Ball.ycor() < -290:
            Ball.sety(-290)
            Ball.dy *= -1     

        if Ball.xcor() > 390:
            Ball.goto(0,0)
            Ball.dx *= -1 
            score_a +=1 
            pen.clear()
            pen.write(f"player A:{score_a} player B:{score_b}",align="center",font=("Courier",24,"normal"))
        
        if Ball.xcor() <- 390:
            Ball.goto(0,0)
            Ball.dx *= -1
            score_b +=1
            pen.clear()
            pen.write(f"player A:{score_a} player B:{score_b}",align="center",font=("Courier",24,"normal"))
        
        #paddle-ball collision
        if (Ball.xcor() > 340) and (Ball.xcor() < 350) and (Ball.ycor() < paddle_B.ycor()+40 and Ball.ycor() > paddle_B.ycor()-40):
            Ball.setx(340)
            Ball.dx *= -1
 
        if (Ball.xcor() < -340) and (Ball.xcor() > -350) and (Ball.ycor() < paddle_A.ycor()+40 and Ball.ycor() > paddle_A.ycor()-40):
            Ball.setx(-340)
            Ball.dx *= -1    
          



except turtle.Terminator:
    print("Game closed gracefully.")
  

