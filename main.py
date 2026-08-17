import pygame 
import random
import math
from pygame import mixer
pygame.init()
window=pygame.display.set_mode((500,700))
pygame.display.set_caption("space shooter")

backgrand=pygame.image.load("backgrand11.jpg").convert()
backgrand=pygame.transform.scale(backgrand,(500,700))

mixer.music.load("menu.ogg")
mixer.music.play(-1)

rocket=pygame.image.load('rocket.png')
rocketX=140
rocketY=580
move=0

Allscore=0
font=pygame.font.Font("freesansbold.ttf",36)
scoreX=20
scoreY=20


stone=[]
stoneX=[]
stoneY=[]
stoneMoveX=[]
stoneMoveY=[]
stoneNumber=6 

for i in range(stoneNumber):
    stone.append(pygame.image.load('stone.jpg'))
    stoneX.append(random.randint(0,540))
    stoneY.append(random.randint(30,100))
    stoneMoveX.append(1.5)
    stoneMoveY.append(30)

bullet=pygame.image.load('laserRed.png')
bulletX=0
bulletY=580
bulletMoveX=0
bulletMoveY=30
bullet_state='ready'

def Rocket(X,Y):
    window.blit(rocket,(X,Y))

def Stone(X,Y,i):
    window.blit(stone[i],(X,Y))

def Bullet(X,Y):
    global bullet_state
    bullet_state='shoot'
    window.blit(bullet,(X+45,Y+10))  
    
def Scores(X,Y):
    score=font.render("Score : "+str(Allscore),True,(255,255,255))
    window.blit(score,(X,Y))

def GameOver():
    gameover=font.render("GAME OVER ",True,(255,255,255))
    window.blit(gameover,(150,150))
    
def Fire(stoneX,stoneY,bulletX,bulletY):
    d=math.sqrt((math.pow(stoneX-bulletX,2))+(math.pow(stoneY-bulletY,2)))
    if d<20:
        return True
    else: 
        return False
r=True
while r:
    window.blit(backgrand,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            r=False
        
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                move=move-1.5
            if event.key==pygame.K_RIGHT:
                move=move+1.5
            if event.key==pygame.K_SPACE:
                if bullet_state is 'ready':
                    bulletX=rocketX
                    Bullet(bulletX,bulletY)  
                  
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_RIGHT or event.key==pygame.K_LEFT:
                move=0
                
    #---------rocket--------------            
    if rocketX<=0:
        rocketX=0
    elif rocketX>=400:
        rocketX=400
    rocketX=rocketX+move  
    #---------stone----------------
    for i in range(stoneNumber):
        stoneX[i]=stoneX[i]+stoneMoveX[i]
        if stoneX[i]<=0:
            stoneMoveX[i]=2
            stoneY[i]=stoneY[i]+stoneMoveY[i] 
        elif stoneX[i]>=460:
            stoneMoveX[i]=-2
            stoneY[i]=stoneY[i]+stoneMoveY[i]
            
        fire=Fire(stoneX[i],stoneY[i],bulletX,bulletY)
        if stoneY[i]>540:
            for j in range(stoneNumber):
                stoneY[j]=1000
            GameOver()
            break
        if fire:
            bulletY=580
            bullet_state='ready'
            Allscore+=1
            stoneX[i]=random.randint(0,540)
            stoneY[i]=random.randint(30,100)
        Stone(stoneX[i],stoneY[i],i) 
    
        
    if bulletY<=0:
        bulletY=580
        bullet_state='ready'
    if bullet_state is "shoot":
        Bullet(bulletX,bulletY) 
        bulletY-=bulletMoveY 
        bulletsound=mixer.Sound("pew.wav")
        bulletsound.play()
    
    Scores(scoreX,scoreY)
    Rocket(rocketX,rocketY)
    pygame.display.update()