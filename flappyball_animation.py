import pgzrun
import random

TITLE = "FlappyBall Game"
WIDTH = 800
HEIGHT = 600

red = random.randint(0,255)
green = random.randint(0,255)
blue = random.randint(0,255)
GRAVITY = 2000

class Ball():

    def __init__(self):
        print("Making new ball...")
        self.x = 400
        self.y = 300
        self.vx = 200
        self.vy = 0 
        self.radius = 40
    
    def draw(self):
        pos = (self.x,self.y)   
        screen.draw.filled_circle(pos, self.radius, (blue,red,green))
        
ball = Ball()

def draw():
    screen.clear()
    ball.draw()

def update(dt):
    uy = ball.vy
    ball.vy += GRAVITY + dt
    ball.y += (uy+ball.vy) * 0.5 * dt

    if ball.y > HEIGHT - ball.radius:
        ball.y = HEIGHT - ball.radius 
        ball.vy = -ball.vy * 0.9 
    
    ball. x += ball.vx *dt 
    if ball.x > WIDTH - ball.radius or ball.x < ball.radius:
        ball.vx = -ball.vx

def on_key_down(key):
    if key == keys.SPACE:
        ball.vy = 500

pgzrun.go()