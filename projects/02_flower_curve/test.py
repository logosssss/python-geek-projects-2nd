import math
import turtle


class Spiro:
    def __init__(self, xc, yc, R, r, l):
        self.t=turtle.Turtle()
        self.t.shape("turtle")
        self.step = 5
        self.drawingComplete = False
        self.setparams(xc, yc, R, r, l)
        self.reset()

    def setparams(self, xc, yc,col, R, r, l):
        self.xc = xc
        self.yc = yc
        self.R = R
        self.r = int(r)
        self.l = l
        self.col = col
        gcdVal = math.gcd(self.r, self.R)
        self.nRot = self.r//gcdVal
        self.k = r/float(R)
        self.t.color(*col)
        self.a = 0
    
    def restart(self):
        self.drawingComplete = False
        self.t.showturtle()
        self.t.up()
        R,k,l = self.R,self.k,self.l
        a = 0.0
        x = R*(1-k)*math.cos(a) + l*math.cos((1-k)*a)
        y = R*(1-k)*math.sin(a) - l*math.sin((1-k)*a)
        self.t.setpos(self.xc+x,self.yc+y)
        self.t.down()


    def draw(self):
        if self.a < 360*self.nRot:
            self.t.setheading(self.a)
            x = (self.R-self.r)*math.cos(self.a) + self.l*math.cos(self.k*self.a)