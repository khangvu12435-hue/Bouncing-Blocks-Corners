import pygame
import random
import playsound
import threading
import keyboard
import math

#Instance variables
width = 1200
height = 540
screen = pygame.display.set_mode((width,height))
run = True
pygame.mixer.init()
begin = False;

class entity():
    def __init__(self,x,y,velocityx,velocityy,size,color,sfx):
        self.x = x
        self.y = y
        self.velocityx = velocityx
        self.velocityy = velocityy
        self.size = size
        self.color = color
        self.sfx = sfx
    

#Functions
def updatePosition(player):
      player.x +=player.velocityx
      player.y +=player.velocityy


def drawEntity(player):
    pygame.draw.rect(screen,player.color,(player.x,player.y,player.size,player.size))

def wallBounce(player):
    if player.x >= width-player.size or player.x <= 0:
        player.velocityx*=-1
        sound = pygame.mixer.Sound(player.sfx)
        sound.play()
    if player.y >= height-player.size or player.y <= 0:
        player.velocityy *= -1
        sound = pygame.mixer.Sound(player.sfx)
        sound.play()

def detectCorner(player):
    lenience = 2
    wall = [0,width-player.size]
    ceiling = [0,height-player.size]
    for leftright in wall:
        for topbottom in ceiling:
            if (player.x < leftright + lenience and player.x > leftright - lenience) and (player.y < topbottom + lenience and player.y > topbottom - lenience):
                player.color = (255,255,255)
                return True
            return False

x=0
y=0
def calculateVelocity(speed):
    global x,y
    x = random.randint(0,100)-50
    y = random.randint(0,100)-50
    magnitude = math.sqrt(x**2+y**2)
    x*=speed/magnitude
    y*=speed/magnitude
                
        
    

#Objects
calculateVelocity(1.5)
box1 = entity(300,270,x,y,50,(0,0,255),"ping.wav")
calculateVelocity(0.5)
box2 = entity(900,270,x,y,200,(255,0,0), "pong.wav")

boxes = [box1,box2]




while run:
    if keyboard.is_pressed("p"):
        begin = True
    if begin:
        pygame.display.flip()
        screen.fill((20,20,20))


        for box in boxes:
            wallBounce(box)
            updatePosition(box)
            drawEntity(box)
            detectCorner(box)


        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                run = False

