#---------------------------------------------------Clicker Game---------------------------------------------------------------------------

#-------------------------------------------------Pygame Initialising-------------------------------------------------------------------------------------------
import pygame
import os
pygame.init()
pygame.display.init()

#Game screen
win = pygame.display.set_mode((600,500))
pygame.display.set_caption("COVID Clicker")

#--------------------------------------------------Main Game---------------------------------------------------------------------------------------------------
#Images
image = pygame.image.load("D:\\Programming\\Python\\Clicker game\\sars2.jpg")

#Variables
run = True #Only if this is "True", the game will run
score = 0 #The score you accumulated
gameScreens = 0 #The screen that you are in: (0 = start screen), (1 = main game screen), (2 = shop screen) 
varScr = 0 #When "Back" button is pressed this dicides which screen to go to: (0 = start screen), (1 = main game screen)
noOfWbcs = 0 #The number of "WBC" clickers
noOfTablets = 0 #The number of "Tablets" clicker
noOfInjections = 0 #The number of "Injection" clickers
t = 0 #This is for the timer 

#Loading up a save state if it exists
if os.path.isfile("save.txt"): #Checks if a save exists
	try:
		with open("save.txt", 'r') as f: #This allows us to read from the save
			save = f.read().split(",") #Reading the save and converting it to a list
			score = int(save[0]) #Getting the score from save 
			noOfWbcs = int(save[1]) #Getting the number of "WBC" clickers from save
			noOfTablets = int(save[2]) #Getting the number of "Tablets" clicker from save
			noOfInjections = int(save[3]) #Getting the number of "Injection" clicker from save
	except ValueError:
		os.remove("save.txt")
#Fonts
scoreFont = pygame.font.Font('freesansbold.ttf',30)
buttonFont = pygame.font.Font("freesansbold.ttf",20)
startFont = pygame.font.Font("freesansbold.ttf",50)
titleFont = pygame.font.Font("freesansbold.ttf",60)

#All the defititions
def start_button(): #This is the start button
	global startButton
	startButton = pygame.draw.rect(win,(0,0,0),(200,200,200,50))
	win.blit(startFont.render("Start", True, (255,255,255)),(240,200))

def shop_button(x,y): #This is the shop button. Used twice
	global shopButton
	shopButton = pygame.draw.rect(win,(0,0,0),(x,y,200,60))
	win.blit(startFont.render("Shop", True, (255,255,255)),(x+40,y+5))

def quit_button(): #This is the quit button
	global quitButton
	quitButton = pygame.draw.rect(win,(0,0,0),(200,350,200,50))
	win.blit(startFont.render("Quit", True, (255,255,255)),(240,350))

def back_button(x,y): #This is the back button. Used twice
	global backButton
	backButton = pygame.draw.rect(win,(0,0,0),(x,y,75,30))
	win.blit(buttonFont.render("<BACK", True, (255,255,255)),(x+5,y+5))

def displayScore(x,y): #This displays the score. Used twice
	win.blit(scoreFont.render("Score = "+ str(score),True,(0,0,0)),(x,y))

def start_screen(): #This is the start screen
	pygame.draw.rect(win,(0,0,0),(10,10,580,100))
	win.blit(titleFont.render("COVID CLICKER!!!", True,(255,255,255)),(30,30))
	start_button()
	shop_button(200,270)
	quit_button()

def game_screen(): #This is the main game screen
	global circle
	circle = pygame.draw.circle(win,(0,0,0),(300,250),70,1)
	win.blit(image,(230,180))
	displayScore(10,10)
	back_button(520,10)
	shop_button(290,10)

def shop_screen(): #This is the shop screen
	global wbc, tablet, injection
	pygame.draw.rect(win, (0,0,0), (250,10,120,50))
	win.blit(startFont.render("BUY", True, (255,255,255)),(260,10))
	pygame.draw.rect(win, (0,0,0), (50,100,220,50))
	win.blit(startFont.render("Clickers", True, (255,255,255)),(60,100))
	pygame.draw.rect(win, (0,0,0), (300,100,120,50))
	win.blit(startFont.render("Cost", True, (255,255,255)),(305,100))
	pygame.draw.rect(win, (0,0,0), (450,100,120,50))
	win.blit(startFont.render("CPS", True, (255,255,255)),(460,100))
	win.blit(scoreFont.render("50", True, (0,0,0)),(340,180))
	win.blit(scoreFont.render("2", True, (0,0,0)),(500,180))
	win.blit(scoreFont.render("100", True, (0,0,0)),(330,260))
	win.blit(scoreFont.render("4", True, (0,0,0)),(500,260))
	win.blit(scoreFont.render("500", True, (0,0,0)),(330,330))
	win.blit(scoreFont.render("10", True, (0,0,0)),(495,330))
	back_button(5,10)
	displayScore(430,20)
	#These are the 3 clickers
	wbc = Clickers(surface=win, rect=(90,170,110,40), font=scoreFont, text="WBCs")
	tablet = Clickers(surface=win, rect=(80,250,130,40), font=scoreFont, text="Tablets")
	injection = Clickers(surface=win, rect=(65,330,165,40), font=scoreFont, text="Injections")

def click(no1, no2, no3): #Automatically clicks i.e auto clicker
	global score, t, noOfWbcs, noOfTablets, noOfInjections
	if pygame.time.get_ticks()-t > 1000:
		t = pygame.time.get_ticks()
		if noOfWbcs > 0: score += no1*2
		if noOfTablets > 0: score += no2*4
		if noOfInjections > 0: score += no3*10

#This is the Clickers class
class Clickers:
	def __init__(self, **kwargs):
		self.kwargs = kwargs
		self.draw()

	def draw(self):
		self.hitbox = pygame.draw.rect(self.kwargs["surface"], (0,0,0), self.kwargs["rect"])
		self.kwargs["surface"].blit(self.kwargs["font"].render(self.kwargs["text"],True,(255,255,255)),(self.kwargs["rect"][0]+10,self.kwargs["rect"][1]+5))

#---------------------------------------------Main Game loop---------------------------------------------------------
while run:
	pygame.time.delay(50)
	#Checking for any events
	for event in pygame.event.get():
		if event.type == pygame.QUIT: run = False #Exiting the main loop
		if event.type == pygame.MOUSEBUTTONDOWN: #Checking for button presses
			pos= pygame.mouse.get_pos()
			if gameScreens == 0:#Start Screen
				if startButton.collidepoint(pos) and event.button == 1: gameScreens = 1
				elif quitButton.collidepoint(pos) and event.button == 1: run = False
				elif shopButton.collidepoint(pos) and event.button == 1: 
					gameScreens = 2
					varScr = 0
			elif gameScreens == 1:#Game Screen
				if circle.collidepoint(pos) and event.button == 1: score += 1
				elif shopButton.collidepoint(pos) and event.button == 1: 
					gameScreens = 2
					varScr = 1
				elif backButton.collidepoint(pos) and event.button == 1: gameScreens = 0
			elif gameScreens == 2:#Shop Screen
				if backButton.collidepoint(pos) and event.button == 1: gameScreens = varScr
				elif wbc.hitbox.collidepoint(pos) and event.button == 1 and score >= 50: 
					noOfWbcs += 1  
					score -= 50
				elif tablet.hitbox.collidepoint(pos) and event.button == 1 and score >= 100: 
					noOfTablets += 1  
					score -= 100
				elif injection.hitbox.collidepoint(pos) and event.button == 1 and score >= 500: 
					noOfInjections += 1  
					score -= 500
	#Displaying the game screens
	win.fill((255,255,255))
	if gameScreens == 0: start_screen()
	elif gameScreens == 1: game_screen()
	else: shop_screen()
	click(noOfWbcs, noOfTablets, noOfInjections) #Make the auto clickers click every second
	pygame.display.update() #Updating the screen	
pygame.quit() #Quiting the game

#---------------------------------------------Saving--------------------------------------------------------------
with open("save.txt", "w") as f:
	save = f'{score}, {noOfWbcs}, {noOfTablets}, {noOfInjections}'
	f.write(save)