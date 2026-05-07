import pygame, random, os#Importing Pygame and Random
pygame.init() #Initailizing Pygame
WIDTH = HEIGHT = 500 #Declaring Width and Height of the Window
WIN = pygame.display.set_mode((WIDTH, HEIGHT)) #Making a Pygame Window
pygame.display.set_caption("Minesweeper") #Setting the caption

#=====================================Functions=========================================
def makeBoard(width, height, mines): #Making the board
	mineVal = 10 
	board = [[0 for i in range(width)] for i in range(height)]
	minesPos = getMinesPos(board, mines)
	for i in minesPos:
		board[i[0]][i[1]] = mineVal
	for i in range(height):
		for j in range(width):
			if board[i][j] == 0:
				board[i][j] = noOfMines(board, i, j, mineVal)
	return board, minesPos

def noOfMines(b, i, j, val): #Getting the number of mines surrounding the tile
	n = 0
	if i != 0:
		if j != 0 and b[i-1][j-1] == val:
			n += 1
		if b[i-1][j] == val:
			n += 1
		if j != len(b[i]) - 1 and b[i-1][j+1] == val:
			n += 1
	if j != 0 and b[i][j-1] == val:
		n += 1
	if j != len(b[i]) - 1 and b[i][j+1] == val:
		n += 1
	if i != len(b)-1:
		if j != 0 and b[i+1][j-1] == val:
			n += 1
		if b[i+1][j] == val:
			n += 1
		if j != len(b[i]) - 1 and b[i+1][j+1] == val:
			n += 1
	return n

def getMinesPos(b, mines): #Get the position of mines in the board
	minesPos = []
	while len(minesPos) < mines:
		row = random.randrange(len(b))
		col = random.randrange(len(b[0]))
		if not (row, col) in minesPos:
			minesPos.append((row, col))
	return minesPos
buttons = {} #Buttons dictionary
def drawText(screen, x, y, txt, size,fg=(0,0,0), bg=(255,255,255), button=False, center=False): #Draw Text or a Button
	font = pygame.font.Font("freesansbold.ttf", size)
	text = font.render(txt, True, fg, bg)
	textRect = text.get_rect()
	if not center:
		textRect.centerx = x + (textRect[2] // 2)
		textRect.centery = y + (textRect[3] // 2)
	else:
		textRect.centerx = x
		textRect.centery = y
	screen.blit(text, textRect)
	pygame.display.update()
	if button and txt not in buttons: buttons[txt] = textRect

def drawBoard(WIN, x, y, board, cellSize, flaggedTiles, exposedTiles, gameOver): #Draw the board
	global score, timesWon
	a = 0
	pygame.draw.rect(WIN, (0, 255, 0), (x, y, len(board[0])*cellSize, len(board)*cellSize))
	for i in range(len(board)):
		for j in range(len(board[i])):
			a += 1
			if a % 2 == 1: pygame.draw.rect(WIN, (0, 200, 0), (j*cellSize, i*cellSize, cellSize, cellSize))
	for i in flaggedTiles:
		row = i[1]
		col = i[0]
		WIN.blit(tiles[9], (col*cellSize, row*cellSize))
	for i in exposedTiles:
		row = i[1]
		col = i[0]
		WIN.blit(tiles[board[row][col]], (col*cellSize, row*cellSize))
		if board[row][col] == 0:
			if row-1 >= 0:
				if col-1 >= 0 and (col-1, row-1) not in exposedTiles: exposedTiles.append((col-1, row-1))
				if (col, row-1) not in exposedTiles: exposedTiles.append((col, row-1))
				if col+1 < len(board[0]) and (col+1, row-1) not in exposedTiles: exposedTiles.append((col+1, row-1)) 
			if col-1 >= 0 and (col-1, row) not in exposedTiles: exposedTiles.append((col-1, row))
			if col+1 < len(board[0]) and (col+1, row) not in exposedTiles: exposedTiles.append((col+1, row))
			if row+1 < len(board):
				if col-1 >= 0 and (col-1, row+1) not in exposedTiles: exposedTiles.append((col-1, row+1))
				if (col, row+1) not in exposedTiles: exposedTiles.append((col, row+1))
				if col+1 < len(board[0]) and (col+1, row+1) not in exposedTiles: exposedTiles.append((col+1, row+1))
	if not gameOver:
		if len(exposedTiles) + totalMines >= len(board) * len(board[0]):
			gameOver = True
			timesWon += 1

#---------------------------------------------------SCREENS------------------------------------------------------------------------
def startScreen(): #Start Screen
	drawText(WIN, 0, 0, "MINESWEEPER", 67)
	drawText(WIN, 200, 150, "PLAY", 40, button=True)
	drawText(WIN, 130, 200, "STATISTICS", 40, button=True)
	drawText(WIN, 200, 250, "QUIT", 40, button=True)
	drawText(WIN, 197, 300, "EASY", 40, button=True)
	drawText(WIN, 175, 350, "MEDIUM", 40, button=True)
	drawText(WIN, 198, 400, "HARD", 40, button=True)

def gameScreen(): #Game Screen
	drawBoard(WIN, 0, 0, board, cellSize, flaggedTiles, exposedTiles, gameOver)
	if gameOver:
		drawText(WIN, 200, 410, "RETRY", 40, button=True)
		drawText(WIN, 150, 455, "MAIN MENU", 40, button=True)

def statScreen(): #Statistics Screen
	drawText(WIN, 0, 0, "BACK", 40, button=True)
	drawText(WIN, WIDTH//2, 100, "STATISTICS", 40, center=True)
	drawText(WIN, WIDTH//2, 200, f"Total no of times played : {timesPlayed}", 20,fg=(255,255,255), bg=(0,0,0), center=True)
	drawText(WIN, WIDTH//2, 300, f"Times Won : {timesWon}", 20,fg=(255,255,255), bg=(0,0,0), center=True)
	drawText(WIN, WIDTH//2, 400, f"Times Lost : {timesLost}", 20,fg=(255,255,255), bg=(0,0,0), center=True)

#Sprites
# tiles = [pygame.image.load("tile_0.png"), pygame.image.load("tile_1.png"), pygame.image.load("tile_2.png"), pygame.image.load("tile_3.png"), pygame.image.load("tile_4.png"), pygame.image.load("tile_5.png"), pygame.image.load("tile_6.png"), pygame.image.load("tile_7.png"), pygame.image.load("tile_8.png"), pygame.image.load("tile_flag.png"), pygame.image.load("tile_mine.png")]
tiles = []
assetsPath = "D:\\Programming\\Python\\Minesweeper\\assets\\"
for f in os.listdir(assetsPath):
	tiles.append(pygame.image.load(f"{assetsPath}{f}"))

#Variables
#EASY Mode = 5, 6, 5; MEDIUM Mode = 7, 8, 10; HARD Mode = 9, 10, 15
exposedTiles = [] #Positon of exposed tiles
flaggedTiles = [] #Positon of flagged tiles

screen = 0 #Screen No
width = 5 #Width of the board
height = 6 #Height of the board
totalMines = 5 #Total number of mines in the board
cellSize = 50 #Size of each cell
run = True
gameOver = False
clock = pygame.time.Clock()
board, minesPos = makeBoard(width, height, totalMines)
#Stats that are saved
if os.path.isfile("D:\\Programming\\Python\\Minesweeper\\save.txt"):
	try:
		with open("D:\\Programming\\Python\\Minesweeper\\save.txt",'r') as f:
			tempStats = f.read()
			tempStats = tempStats.split(',')
			statsList = {}
			for x in tempStats:
				y = x.split(':')
				statsList[y[0]] = y[1]
			timesPlayed = int(statsList["times_played"])
			timesWon = int(statsList["times_won"])
			timesLost = int(statsList["times_lost"])
			
	except ValueError:
		os.remove("D:\\Programming\\Python\\Minesweeper\\save.txt")
else:
	timesPlayed = 0
	timesWon = 0
	timesLost = 0

#Main Loop
while run:
	for event in pygame.event.get():
		if event.type == pygame.QUIT: run = False
			
		elif event.type == pygame.MOUSEBUTTONDOWN:
			pos = pygame.mouse.get_pos()
			if screen == 0:
				if len(buttons) > 0 and event.button == 1:
					if buttons["PLAY"].collidepoint(pos):
						screen = 1
						WIN.fill((0,0,0))
						board, minesPos = makeBoard(width, height, totalMines)
						exposedTiles = []
						flaggedTiles = []
						gameOver = False
						timesPlayed += 1
					elif buttons["STATISTICS"].collidepoint(pos):
						WIN.fill((0,0,0))
						screen = 2
					elif buttons["QUIT"].collidepoint(pos): run = False
					elif buttons["EASY"].collidepoint(pos):
						width = 5
						height = 6
						totalMines = 5
					elif buttons["MEDIUM"].collidepoint(pos):
						width = 7
						height = 8
						totalMines = 10
					elif buttons["HARD"].collidepoint(pos):
						width = 9
						height = 8
						totalMines = 15

			elif screen == 1:
				x = pos[0] // cellSize
				y = pos[1] // cellSize
				if not gameOver:
					if x < len(board[0]) and y < len(board):
						if event.button == 1 and (x,y) not in exposedTiles and (x,y) not in flaggedTiles:
							exposedTiles.append((x,y))
							if (y,x) in minesPos:
								timesLost += 1
								gameOver = True
								for i in minesPos:
									exposedTiles.append((i[1], i[0]))
						elif event.button == 3 and (x,y) not in exposedTiles:
							if (x,y) not in flaggedTiles:
								flaggedTiles.append((x,y))
							elif (x,y) in flaggedTiles:
								flaggedTiles.remove((x,y))

				else:
					if len(buttons) > 0:
						if buttons["RETRY"].collidepoint(pos) and event.button == 1:
							WIN.fill((0,0,0))
							board, minesPos = makeBoard(width, height, totalMines)
							gameOver = False
							exposedTiles = []
							flaggedTiles = []
							timesPlayed += 1

						if buttons["MAIN MENU"].collidepoint(pos) and event.button == 1:
							screen = 0
							WIN.fill((0,0,0))
							gameOver = False
			elif screen == 2:
				if len(buttons) > 0:
					if buttons["BACK"].collidepoint(pos) and event.button == 1:
						screen = 0
						WIN.fill((0,0,0))
	clock.tick(30)
	
	if screen == 0: startScreen()
	elif screen == 1: gameScreen()
	elif screen == 2: statScreen()

	pygame.display.update()

pygame.quit()
with open("D:\\Programming\\Python\\Minesweeper\\save.txt", 'w') as f:
	f.write(f"times_played:{timesPlayed},times_won:{timesWon},times_lost:{timesLost}")