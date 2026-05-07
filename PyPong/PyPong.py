#Initial greetings
print("""Hello!!! Welcome to PYPONG. This is my first proper game inspiried by 'PONG'. I hope you enjoy.
And for the controls:
Press 'w' and 's' to move Player 1(Left side).
Press 'Up' and 'Down' 'arrow keys' to move Player 2(Right side).
For 1 player mode you can use Player1 or Player2 controls.
You can press 'Enter', 'P' or 'Space' keys to pause the game.
You need to use the mouse to select a button.
To select the no. of players and the difficulty go to 'options' menu.
By default the game is in '2 player' 'medium' difficulty mode.


""")
#Initialising pygame
import pygame
pygame.time.wait(1000)
pygame.init()
width = 1000
height = 500
win = pygame.display.set_mode((width, height))
pygame.display.set_caption('PyPong')

#Sounds
ballSound = pygame.mixer.Sound("pong.wav")

#Fonts
startFont = pygame.font.Font('freesansbold.ttf',30)
optionsFont = pygame.font.Font('freesansbold.ttf',25)
titleFont = pygame.font.Font('freesansbold.ttf',100)
headingFont = pygame.font.Font('freesansbold.ttf',50)
font = pygame.font.Font('freesansbold.ttf',20)

#Main game Variables
screen = 0
noOfPlayers = 2
difficulty = 2
player1X = 50
player2X = width-50
player1Y = 200
player2Y = 200
playerWidth = 20
playerHeight = 100
ballX = 475
ballY = 225
ballSpeed = 10
directionX = 1
directionY = 1
scoreA = 0
scoreB = 0

#Functions
def firstScreen():
	win.fill((255,255,255))
	pygame.draw.rect(win,(0,0,0),(30,30,width-60,150))
	win.blit(titleFont.render("PYPONG",True,(255,255,255)),(300,60))
	win.blit(font.render("My Email : sohanroy767@gmail.com",True,(0,0,0)),(10,height-25))

def startText():
	win.blit(startFont.render("START",True,(255,255,255)),(450,263))

def optionsText():
	win.blit(optionsFont.render("OPTIONS",True,(255,255,255)),(440,325))

def quitText():
	win.blit(startFont.render("QUIT",True,(255,255,255)),(460,383))

def optionsScreen():
	win.fill((255,255,255))
	pygame.draw.rect(win,(0,0,0),(400,20,200,50))
	win.blit(headingFont.render("Players",True,(255,255,255)),(410,20))
	pygame.draw.rect(win,(0,0,0),(380,250,240,50))
	win.blit(headingFont.render("Difficulty",True,(255,255,255)),(385,250))

def pauseMenu():
	global resume, restart, mainMenu
	win.fill((255,255,255))
	resume = pygame.draw.rect(win,(0,0,0),(400,100,200,45))
	win.blit(headingFont.render("Resume",True,(255,255,255)),(402,102))
	restart = pygame.draw.rect(win,(0,0,0),(400,200,200,45))
	win.blit(headingFont.render("Restart",True,(255,255,255)),(410,202))
	mainMenu = pygame.draw.rect(win,(0,0,0),(350,300,300,45))
	win.blit(headingFont.render("Main Menu",True,(255,255,255)),(365,302))

def num1():
	win.blit(headingFont.render("1",True,(255,255,255)),(323,115))
	  
def num2():
	win.blit(headingFont.render("2",True,(255,255,255)),(675,115))

def easy():
	win.blit(optionsFont.render("Easy",True,(255,255,255)),(320,365))
def medium():
	win.blit(optionsFont.render("Medium",True,(255,255,255)),(455,365))
def hard():
	win.blit(optionsFont.render("Hard",True,(255,255,255)),(620,365))
def back():
	win.blit(startFont.render("< Back",True,(255,255,255)),(15,15))
		  
#Drawing 
def reDrawWindow():
	win.fill((0,0,0))
	player1 = pygame.draw.rect(win,(255,255,255),(player1X,player1Y,playerWidth,playerHeight))
	player2 = pygame.draw.rect(win,(255,255,255),(player2X,player2Y,playerWidth,playerHeight))
	pygame.draw.rect(win,(255,255,255),(ballX,ballY,20,20))

def scoringA(x,y):
	score1 = font.render("Player 1 : " + str(scoreA),True,(255,255,255))
	win.blit(score1, (x,y))

def scoringB(x,y):
	score2 = font.render("Player 2 : "+str(scoreB),True,(255,255,255))
	win.blit(score2,(x,y))
					
#Main Game
run = True
while run:
	leftClick,middleClick,rightClick = pygame.mouse.get_pressed()
	pos = pygame.mouse.get_pos()
		  
	pygame.time.delay(50)
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			run = False
	keys = pygame.key.get_pressed()
							  
#Screens
	#Title Screen
	if screen == 0:
		firstScreen()
		startButton = pygame.draw.rect(win,(0,0,0),(430,250,140,50))
		startText()
		optionsButton = pygame.draw.rect(win,(0,0,0),(430,310,140,50))
		optionsText()
		quitButton = pygame.draw.rect(win,(0,0,0),(430,370,140,50))
		quitText()
		#ButtonClicks
		if startButton.collidepoint(pos) and leftClick:
			screen = 1
		if optionsButton.collidepoint(pos) and leftClick:
			screen = 2
		if quitButton.collidepoint(pos) and leftClick:
			run = False
		  #Options Screen
	if screen == 2:
		optionsScreen()
		no1 = pygame.draw.rect(win,(0,0,0),(300,100,75,75))
		num1()
		no2 = pygame.draw.rect(win,(0,0,0),(650,100,75,75))
		num2()
		easyButton = pygame.draw.rect(win,(0,0,0),(300,350,100,50))
		easy()
		mediumButton = pygame.draw.rect(win,(0,0,0),(450,350,105,50))
		medium()
		hardButton = pygame.draw.rect(win,(0,0,0),(600,350,100,50))
		hard()
		backButton = pygame.draw.rect(win,(0,0,0),(10,10,110,40))
		back()
		#Button clicks
		if no1.collidepoint(pos) and leftClick:
			noOfPlayers = 1
		if no2.collidepoint(pos) and leftClick:
			noOfPlayers = 2
		if easyButton.collidepoint(pos) and leftClick:
			difficulty = 0
			ballSpeed = 10
		if mediumButton.collidepoint(pos) and leftClick:
			difficulty = 1
			ballSpeed = 20
		if hardButton.collidepoint(pos) and leftClick:
			difficulty = 2
			ballSpeed = 30
		if backButton.collidepoint(pos) and leftClick:
			screen = 0
		  
		#Start Game
	if screen == 1:
	#Controls
		if(keys[pygame.K_w] and player1Y > 0):
			player1Y -= 20
			if noOfPlayers == 1:
				player1Y -= 10
				player2Y = player1Y
		if(keys[pygame.K_s] and height > (player1Y+playerHeight)):
			player1Y += 20
			if noOfPlayers == 1:
				player1Y += 10
				player2Y = player1Y
		if(keys[pygame.K_UP] and player2Y > 0):
			player2Y -= 20
			if noOfPlayers == 1:
				player2Y -= 10
				player1Y = player2Y
		if(keys[pygame.K_DOWN] and height > (player2Y+playerHeight)):
			player2Y += 20
			if noOfPlayers == 1:
				player2Y += 10
				player1Y = player2Y
		if(keys[pygame.K_p] or keys[pygame.K_RETURN] or keys[pygame.K_SPACE]):
			screen = 3

				#Ball Positioning and collision
		ballX += ballSpeed * directionX 
		ballY += ballSpeed * directionY 
				
		if(ballY-20<0 or ballY+20>height):
			directionY *= -1
			pygame.mixer.Sound.play(ballSound)
						  
		if(ballX-20<0):
			directionX *= -1
			directionY *= -1
			ballX = 475
			ballY = 225
			scoreB += 1
		if(ballX+20>width):
			directionX *= -1
			directionY *= -1
			ballX = 475
			ballY = 225
			scoreA += 1

		if(ballX > (player2X-10)  and ballX < (player2X+10) and ballY > (player2Y-10) and ballY < (player2Y+playerHeight+10)):
			directionX *= -1
			pygame.mixer.Sound.play(ballSound)
		if(ballX > (player1X-10)  and ballX < (player1X+10) and ballY > (player1Y-10) and ballY < (player1Y+playerHeight+10)):
			directionX *= -1
			pygame.mixer.Sound.play(ballSound)

		reDrawWindow()
		if noOfPlayers == 2:
			scoringA(225,10)
			scoringB(625,10)
	if screen == 3:
		pauseMenu()
		if resume.collidepoint(pos) and leftClick:
			screen = 1
		if restart.collidepoint(pos) and leftClick:
			directionX = 1
			directionY = 1
			scoreA = 0
			scoreB = 0
			ballX = 475
			ballY = 225
			screen = 1
		if mainMenu.collidepoint(pos) and leftClick:
			scoreA = 0
			scoreB = 0
			ballX = 475
			ballY = 225
			screen = 0
				
	pygame.display.update()

pygame.quit()
print("""


Thank You for playing!!!""")
pygame