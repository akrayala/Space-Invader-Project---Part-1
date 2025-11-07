import pygame
import math
import random
screenwidth = 800
screenheight= 500
playerstartx = 370
playerstarty = 380
enemystartymin = 50
enemystartymax = 150
enemyspeedx = 4
enemyspeedy = 40
bulletspeedy = 10
colinsiondistance = 27
pygame.init()
screen = pygame.display.set_mode((screenwidth,screenheight))
background = pygame.image.load("background.png")
pygame.display.set_caption("Space Invador")
icon = pygame.image.load("ufo.png")
pygame.display.set_icon(icon)
playerimage = pygame.image.load("player.png")
playerx = playerstartx
playery = playerstarty
playerxchange = 0

enemyimage = []
enemyx = []
enemyy = []
enemyxchange = []
enemyychange = []
numberofenemies = 6
for i in range(numberofenemies):
    enemyimage.append(pygame.image.load("enemy.png"))
    enemyx.append(random.randint(0,screenwidth - 64))
    enemyy.append(random.randint(enemystartymin,enemystartymax))
    enemyxchange.append(enemyspeedx)
    enemyychange.append(enemyspeedy)
bulletimage = pygame.image.load("bullet.png")
bulletx = 0
bullety = playerstarty
bulletxchange = 0
bulletychange = bulletspeedy
bulletstate = "ready"

scorevalue = 0
font = pygame.font.Font("freesansbold.ttf",32)
textx = 10
texty = 10
overfont = pygame.font.Font("freesansbold.ttf",64)

def showscore(x,y):
    score = font.render("score:"+str(scorevalue),True,(255,255,255))
    screen.blit(score,(x,y))

def gameovertext():
    overtext = overfont.render("Game over",True,(255,255,255))
    screen.blit(overtext,(200,250))
def player(x,y):
    screen.blit(playerimage,(x,y))
def enemy (x,y,i):
    screen.blit(enemyimage[i],(x,y))
def firebullet(x,y):
    global bulletstate
    bulletstate = "fire"
    screen.blit(bulletimage,(x+16,y+10))
def iscollsion(enemyx,enemyy,bulletx,bullety):
    distance = math.sqrt((enemyx - bulletx)**2+(enemyy-bullety)**2)
    return distance < colinsiondistance
running = True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerxchange = -5
            if event.key == pygame.K_RIGHT:
                playerxchange = 5
            if event.key==pygame.K_SPACE and bulletstate == "ready":
                bulletx = playerx
                firebullet(bulletx,bullety)
        if event.type == pygame.KEYUP and event.key in[pygame.K_LEFT,pygame.K_RIGHT]:
            playerxchange = 0
    playerx += playerxchange
    playerx = max(0,min(playerx,screenwidth - 64))
    for i in range(numberofenemies):
        if enemyy[i] > 340:
            for j in range(numberofenemies):
                enemyy[j] = 2000
            gameovertext()
            break
        enemyx[i] += enemyxchange[i]
        if enemyx [i] <= 0 or enemyx [i] >= screenwidth - 64:
            enemyxchange[i] *= -1
            enemyy[i] += enemyychange[i]
        if iscollsion(enemyx[i],enemyy[i], bulletx,bullety):
            bullety = playerstarty
            bulletstate = "ready"
            scorevalue += 1
            enemyx[i] = random.randint(0,screenwidth - 64)
            enemyy[i] = random.randint(enemystartymin,enemystartymax)
        enemy(enemyx[i],enemyy[i],i)
    if bullety <= 0:
        bullety = playerstarty
        bulletstate = "ready"
    elif bulletstate == "fire":
        firebullet(bulletx,bullety)
        bullety -= bulletychange
    player(playerx,playery)
    showscore(textx,texty)
    pygame.display.update()