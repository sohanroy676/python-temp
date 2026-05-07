#Importing pygame and Initialising Pygame Window
import pygame, random
pygame.init()
WIDTH = 300
HEIGHT = 300
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TIC TAC TOE")

#FUNCTIONS
def drawGrid():#Drawing the grid
	for i in range(3):
		pygame.draw.line(WIN, (255,255,255), (i*100, 0), (i*100, HEIGHT)) #Vertical line
		pygame.draw.line(WIN, (255,255,255), (0, i*100), (WIDTH, i*100)) #Horizontal line

def isWinner(b, symbol): #Checking for winners
	if ((b[1] == b[2] == b[3] == symbol) or (b[4] == b[5] == b[6] == symbol) or (b[7] == b[8] == b[9] == symbol) or (b[1] == b[4] == b[7] == symbol) or \
		(b[2] == b[5] == b[8] == symbol) or (b[3] == b[6] == b[9] == symbol) or (b[3] == b[5] == b[7] == symbol) or (b[1] == b[5] == b[9] == symbol)):
		return True
	else: return False

def compMove(b): #Computer Move
	bCopy = b[:]
	possibleSpaces = [x for x in range(1,len(bCopy)) if bCopy[x] == '']
	edges = [i for i in [1,3,7,9] if i in possibleSpaces]
	sides = [i for i in [2,4,6,8] if i in possibleSpaces]
	for symbl in [compSymbol, playerSymbol]: #Checking if there is a winning move
		for i in possibleSpaces:
			bCopy[i] = symbl
			if isWinner(bCopy, symbl):return i
			bCopy[i] = ''
	if len(edges) > 0: return random.choice(edges) #if no winning move then get a random empty edge
	if len(sides) > 0: return random.choice(sides) #if no empty edge then get a random empty edge
	if 5 in possibleSpaces: return 5 #if nothing else is empty
	return 0

def drawSymbol(b): #Draw all the 'X' and 'O'
	font = pygame.font.Font("freesansbold.ttf", 100)
	for i in range(0, len(b)):
		text = font.render(b[i], True, (255,255,255))
		if i == 0: y = -100
		elif i < 4: y = 0
		elif i < 7: y = 100
		else: y = 200
		x = (((i-1) % 3) * 100) + 15
		y += 5
		WIN.blit(text, (x,y))

def isBoardFull(b): #Checking if the board is full
	if '' in b: return False
	else: return True

def gameMoves(b): #The GAME MOVES
	global playerTurn, continueGame
	if continueGame:
		if not isBoardFull(board):
			if isWinner(board, "O"): 
				print("OH NOOOO, You LOst!!!")
				continueGame = False
			if not playerTurn:
				if not isWinner(board, "X"):
					move = compMove(board)
					if move != 0: 
						b[move] = 'O'
						playerTurn = True
					else:
						print("A Tie Game")
						continueGame = False
				else: 
					print("Congrates!!! You Won")
					continueGame = False
		else: 
			print("A TIE GAME!!!")
			continueGame = False

#SCREENS
def titleScreen():
	global optionsButton_rect
	font = pygame.font.Font("freesansbold.ttf", 40)
	text = font.render("TIC TAC TOE", True, (0,0,0),(255,255,255))
	textRect = text.get_rect()
	textRect.centerx = WIDTH // 2
	textRect.centery = 10 + (textRect[3] // 2)
	WIN.blit(text, textRect)
	playButton_rect.centerx = WIDTH // 2
	playButton_rect.centery = HEIGHT // 2
	WIN.blit(playButton_img, playButton_rect)
	optionsButton = font.render("OPTIONS", True, (0,0,0), (255,255,255))
	optionsButton_rect = optionsButton.get_rect()
	optionsButton_rect.centerx = WIDTH // 2
	optionsButton_rect.centery = (HEIGHT - (HEIGHT // 3)) + 50
	WIN.blit(optionsButton, optionsButton_rect)
	pygame.display.update()

def gameScreen(b): #Screen where u play Tic Tac Toe
	drawGrid()
	drawSymbol(b)
	gameMoves(b)
	pygame.display.update()

def gameOverScreen():
	font = pygame.font.Font("freesansbold.ttf", 40)
	text = font.render("GAMEOVER!!!", True, (0,0,0),(255,255,255))
	textRect = text.get_rect()
	textRect.centerx = WIDTH // 2
	textRect.centery = 10 + (textRect[3] // 2)
	WIN.blit(text, textRect)
	retryButton_rect.centerx = WIDTH // 2
	retryButton_rect.centery = HEIGHT // 2
	WIN.blit(retryButton_img, retryButton_rect)
	pygame.display.update()

def optionsScreen():
	global backButton_rect, XButton_rect, YButton_rect
	font = pygame.font.Font("freesansbold.ttf", 20)
	backButton = font.render("<BACK", True, (0,0,0), (255,255,255))
	backButton_rect = backButton.get_rect()
	backButton_rect[0] = 0
	backButton_rect[1] = 0
	WIN.blit(backButton, backButton_rect)
	XButton = font.render("X", True, (0,0,0), (255,255,255))
	XButton_rect = XButton.get_rect()
	XButton_rect[0] = 0
	XButton_rect.centery = HEIGHT // 3
	WIN.blit(XButton, XButton_rect)
	YButton = font.render("Y", True, (0,0,0), (255,255,255))
	YButton_rect = YButton.get_rect()
	YButton_rect[0] = 0
	YButton_rect.centery = HEIGHT - (HEIGHT // 3)
	WIN.blit(YButton, YButton_rect)
	pygame.display.update()	

def drawWin(): #Drawing the window
	global screen, continueGame
	WIN.fill((0,0,0))
	clock.tick(10)
	if screen == 0:
		titleScreen()
	elif screen == 1:
		gameScreen(board)
		if not continueGame:
			screen = 2
	elif screen == 2:
		gameOverScreen()
	elif screen == 3:
		optionsScreen()

#Sprites
playButton_img = pygame.image.load("D:\Programming\Python\Flappy Bird_old\playButton.png")#This image is 64x64
playButton_rect = playButton_img.get_rect()
retryButton_img = pygame.image.load("D:\Programming\Python\Flappy Bird_old\\retryButton.png")#This is also 40x40
retryButton_rect = retryButton_img.get_rect()

#Global Variables
board = ['' for i in range(10)]
playerTurn = True
continueGame = True
playerSymbol = 'X'
compSymbol = 'O'
screen = 0
clock = pygame.time.Clock()
run = True
while run:
	for event in pygame.event.get(): #Checking for events
		if event.type == pygame.QUIT:
			run = False
		elif event.type == pygame.MOUSEBUTTONDOWN:
			pos = pygame.mouse.get_pos()
			if screen == 0:
				if playButton_rect.collidepoint(pos) and event.button == 1:
					screen = 1
				elif optionsButton_rect.collidepoint(pos) and event.button == 1:
					screen = 3
			elif screen == 1:
				x = pos[0] // 100
				y = pos[1] // 100
				index = (x + 1) + (y * 3)
				if board[index] == '':
					board[index] = playerSymbol
					playerTurn = False
			elif screen == 2:
				if retryButton_rect.collidepoint(pos) and event.button == 1:
					screen = 1
					continueGame = True
					board = ['' for i in range(10)]			
			elif screen == 3:
				if backButton_rect.collidepoint(pos) and event.button == 1:
					screen = 0
	drawWin()

pygame.quit()