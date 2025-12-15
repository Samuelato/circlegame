import turtle
import random
import time

colors=["orange","Yellow","green","blue","purple","pink","red","white"]

ellen=turtle.Screen()
pen=turtle.Turtle()

ellen.bgcolor("grey")
starttime=time.time()
for i in range(2):
    pen.up()
    pen.goto(random.randint(-150,150),random.randint(-150,150))
    pen.down()
    pen.pencolor(random.choice(colors))
    pen.circle(random.randint(30,70))
    time.sleep(0.1)
    pen.clear()

endtime=time.time()
totaltime=round(endtime-starttime,2)
pen.up()
pen.goto(0,0)
pen.down()
pen.write("Your total animation time"+str(totaltime))



turtle.done()
