#Initialising and Declaring Pygame
import pygame, os, sys

sys.path.append("D:\\Programming\\Python\\top down\\assets\\")

pygame.init()
WIDTH = 640
HEIGHT = 576
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

#FUNCTIONS
def drawMap():	
	global playerPos, doorLocked, lockingRect, addRect, subRect
	WIN.fill((0,0,0))
	# print(rooms[roomIndex])
	for i in range(len(rooms[roomIndex])):
		for j in range(len(rooms[roomIndex][i])):
			if rooms[roomIndex][i][j] > 0 and rooms[roomIndex][i][j] <= len(tileSprites):
				WIN.blit(tileSprites[rooms[roomIndex][i][j] - 1], (j*tileSize, i*tileSize))
	drawSpecials()
	if playing:
		for i in range(len(playerInventory)):
			x = (i*tileSize)+((WIDTH - (len(playerInventory)*tileSize))//2)
			WIN.blit(inventorySprites[playerInventory[i]], (x, HEIGHT-tileSize))
	else:
		for i in range(1,len(inventorySprites)-2):
			WIN.blit(inventorySprites[i], (i*tileSize-tileSize, HEIGHT-tileSize))
		WIN.blit(inventorySprites[4], (2*tileSize, HEIGHT-tileSize))
		WIN.blit(inventorySprites[3], (WIDTH - 4 * tileSize, HEIGHT-tileSize))
		# WIN.blit(inventorySprites[5], ())
		font = pygame.font.Font("freesansbold.ttf", tileSize)
		lockingText = font.render(str(doorLocked), True, (0,0,0),(255,255,255))
		lockingRect = lockingText.get_rect()
		lockingRect[0] = WIDTH - 3 * tileSize
		lockingRect[1] = HEIGHT - tileSize
		WIN.blit(lockingText, lockingRect)
		addText = font.render('+', True, (0,0,0),(255,255,255))
		addRect = addText.get_rect()
		addRect[0] = WIDTH - (4 * tileSize + addRect[2])
		addRect[1] = HEIGHT - tileSize
		WIN.blit(addText, addRect)
		subText = font.render('-', True, (0,0,0),(255,255,255))
		subRect = subText.get_rect()
		subRect[0] = WIDTH - (4 * tileSize + addRect[2] + subRect[2])
		subRect[1] = HEIGHT - tileSize
		WIN.blit(subText, subRect)
	WIN.blit(playerSprites[0], (playerX[roomIndex]*tileSize, playerY[roomIndex]*tileSize))
	pygame.display.update()

def drawSpecials():
	if playing:
		for i in range(health):
			WIN.blit(inventorySprites[5], (i*tileSize, HEIGHT- tileSize))
	else:
		for i in range(health):
			WIN.blit(inventorySprites[5], (i*tileSize, HEIGHT - 2 * tileSize))

	for i in itemsOnGround[roomIndex]:
		WIN.blit(inventorySprites[i[0]], (i[1]*tileSize, i[2]*tileSize))
	
	for i in doors[roomIndex]:
		if i[2]:
			WIN.blit(inventorySprites[3], (i[0][0]*tileSize, i[0][1]*tileSize))
			WIN.blit(inventorySprites[3], (i[1][0]*tileSize, i[1][1]*tileSize))
		else:
			WIN.blit(inventorySprites[2], (i[0][0]*tileSize, i[0][1]*tileSize))
			WIN.blit(inventorySprites[2], (i[1][0]*tileSize, i[1][1]*tileSize))

def save(location):
	with open(location, 'w') as f:
		for i in range(roomHeight-1):
			for j in range(roomWidth):
				f.write(str(rooms[roomIndex][i][j]))
				f.write(',')
		for j in range(roomWidth-1):
			f.write(str(rooms[roomIndex][-1][j]))
			f.write(',')
		f.write(str(rooms[roomIndex][-1][-1]))
		f.close()
	with open("playerStats.txt", 'w') as f:
		for i in range(len(playerX)-1):
			f.write(str(playerX[i]) + ',')
		f.write(str(playerX[-1]) + ';')
		for i in range(len(playerY)-1):
			f.write(str(playerY[i]) + ',')
		f.write(str(playerY[-1]) + ';')
		for i in range(len(boatEnabled)-1):
			f.write(str(boatEnabled[i]) + ',')
		f.write(str(boatEnabled[-1]) + ';')
		for i in range(len(numOfPlayers)-1):
			f.write(str(numOfPlayers[i]) + ',')
		f.write(str(numOfPlayers[-1]) + ';')
		for i in range(len(playerInventory)-1):
			f.write(str(playerInventory[i]) + ',')
		f.write(str(playerInventory[-1]) + ';')
		f.write(str(health) + ';' + str(gameWon) + ';' + str(playing))

def loadRooms(location):
	with open(location, 'r') as f:
		a = f.read().split(',')
		r = [[] for i in range(roomHeight)]
		for i in range(len(a)):
			r[i//roomWidth].append(int(a[i]))
	return r

def loadPlayerStats():
	global playerX, playerY, boatEnabled, numOfPlayers, playing, health, playerInventory, gameWon
	if os.path.isfile("playerStats.txt"):
		with open("playerStats.txt", 'r') as f:
			playerStats = f.read().split(';')
			playerX = playerStats[0].split(',')
			for i in range(len(playerX)):
				playerX[i] = int(playerX[i])
			playerY = playerStats[1].split(',')
			for i in range(len(playerY)):
				playerY[i] = int(playerY[i])
			boatEnabled = playerStats[2].split(',')
			for i in range(len(boatEnabled)):
				if boatEnabled[i] == "True": boatEnabled[i] = True
				else: boatEnabled[i] = False
			numOfPlayers = playerStats[3].split(',')
			for i in range(len(numOfPlayers)):
				numOfPlayers[i] = int(numOfPlayers[i])
			playerInventory = playerStats[4].split(',')
			for i in range(len(playerInventory)):
				playerInventory[i] = int(playerInventory[i])
			health = int(playerStats[5])
			if playerStats[6] == "True": gameWon = True
			else:gameWon = False 		
			if playerStats[7] == "True": playing = True
			else:playing = False			

def pickUp():
	global playerInventory
	for i in itemsOnGround[roomIndex]:
		if i[1] == playerX[roomIndex] and i[2] == playerY[roomIndex]:
			if 0 in playerInventory:
				playerInventory[playerInventory.index(0)] = i[0]
				itemsOnGround[roomIndex].remove(i)

def goThroughDoors():
	global playerInventory
	for i in doors[roomIndex]:
		if (i[0][0] == playerX[roomIndex] and i[0][1] == playerY[roomIndex]):
			if i[2]:
				if 1 in playerInventory:
					playerInventory[playerInventory.index(1)] = 0
					playerX[roomIndex] = i[1][0]
					playerY[roomIndex] = i[1][1]
					doors[roomIndex].remove(i)
			else:
				playerX[roomIndex] = i[1][0]
				playerY[roomIndex] = i[1][1]
				doors[roomIndex].remove(i)

		elif(i[1][0] == playerX[roomIndex] and i[1][1] == playerY[roomIndex]):
			if i[2]:
				if 1 in playerInventory:
					playerInventory[playerInventory.index(1)] = 0
					playerX[roomIndex] = i[0][0]
					playerY[roomIndex] = i[0][1]
					doors[roomIndex].remove(i)
			else:
				playerX[roomIndex] = i[0][0]
				playerY[roomIndex] = i[0][1]
				doors[roomIndex].remove(i)

def loadSprites():
	pass

#VARIABLES
#Integers
tileSize = 32
tileNum = 1
FPS = 30
roomIndex = 0
roomWidth = 20
roomHeight = 16
health = 3

#Boolian
run = True
mouseLeftClicked = False
playing = False
gameWon = False
doorLocked = False

#Arrays
itemsOnGround = [[] for i in range(5)]
doors = [[] for i in range(5)]
if os.path.isfile("room1.txt"):room1 = loadRooms("room1.txt")
else:room1 = [[0 for i in range(roomWidth)] for i in range(roomHeight)]
if os.path.isfile("room2.txt"):room2 = loadRooms("room2.txt")
else:room2 = [[0 for i in range(roomWidth)] for i in range(roomHeight)]
if os.path.isfile("room3.txt"):room3 = loadRooms("room3.txt")
else:room3 = [[0 for i in range(roomWidth)] for i in range(roomHeight)]
if os.path.isfile("room4.txt"):room4 = loadRooms("room4.txt")
else:room4 = [[0 for i in range(roomWidth)] for i in range(roomHeight)]
if os.path.isfile("room5.txt"):room5 = loadRooms("room5.txt")
else:room5 = [[0 for i in range(roomWidth)] for i in range(roomHeight)]
rooms = [room1, room2, room3, room4, room5]
playerX = [-1 for i in range(len(rooms))]
playerY = [-1 for i in range(len(rooms))]
boatEnabled = [False for i in range(len(rooms))]
numOfPlayers = [0 for i in range(len(rooms))]
itemsOnGround = [[] for i in range(len(rooms))]
playerInventory = [0 for i in range(3)]
doors = [[] for i in range(len(rooms))]

path = "D:\\Programming\\Python\\top down\\assets\\"
inventorySprites = [pygame.image.load(f"{path}inventory\\{file}") for file in os.listdir(f"{path}inventory")]
tileSprites = [pygame.image.load(f"{path}tiles\\{file}") for file in os.listdir(f"{path}tiles")]
playerSprites = [pygame.image.load(f"{path}player1.png")]
loadPlayerStats()

#Instances
clock = pygame.time.Clock()

while run:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:run = False
		elif event.type == pygame.KEYDOWN:
			if event.key == 27: #ESC
				rooms[roomIndex] = [[0 for i in range(20)] for i in range(16)]
				playerX[roomIndex], playerY[roomIndex] = (-1,-1)
				playing = False
				playerInventory = [0 for i in range(3)]
				itemsOnGround = [[] for i in range(len(rooms))]
				doors[roomIndex] = []
				numOfPlayers[roomIndex] = 0

			if not playing:
				if event.key == 49 or event.key == 257: tileNum = 1#1
				elif event.key == 50 or event.key == 258: tileNum = 2#2
				elif event.key == 51 or event.key == 259: tileNum = 3#3
				elif event.key == 52 or event.key == 260: tileNum = 4#4
				# elif event.key == 53 or event.key == 261: tileNum = 5#5
				elif event.key == 101: tileNum = 0#E
				elif event.key == 102: #F
					for i in range(len(rooms[roomIndex])):
						if rooms[roomIndex] == 0: rooms[roomIndex] = tileNum
				if event.key == 93:
					roomIndex += 1
					if roomIndex >= len(rooms): roomIndex = 0
				elif event.key == 91:
					roomIndex -= 1
					if roomIndex < 0: roomIndex = len(rooms) - 1
				elif event.key == 102:
					for i in range(len(rooms[roomIndex])):
						for j in range(len(rooms[roomIndex][i])):
							if rooms[roomIndex][i][j] == 0:
								rooms[roomIndex][i][j] = tileNum
			if event.key == 98 and playing and 4 in playerInventory: boatEnabled[roomIndex] = not boatEnabled[roomIndex]#B
			elif event.key == 108:
				rooms[roomIndex] = loadRooms(f"room{roomIndex+1}.txt")
				loadPlayerStats()
			elif event.key == 112: playing = not playing#P
			elif event.key == 115: save(f"room{roomIndex+1}.txt")#S
			elif event.key == 127: run = False#DELETE
			# print(event.key)

		elif event.type == pygame.MOUSEBUTTONDOWN:
			if event.button == 1:
				mouseLeftClicked = True
				if lockingRect.collidepoint(event.pos):
					doorLocked = not doorLocked
				elif addRect.collidepoint(event.pos):
					if tileNum == 1:
						if health < 9: health += 1
				elif subRect.collidepoint(event.pos):
					if tileNum == 1:
						if health > 0: health -= 1


			elif event.button == 3:
				x = event.pos[0] // tileSize
				y = event.pos[1] // tileSize
				if not playing:
					if tileNum == 0:
						if numOfPlayers[roomIndex] == 0 and x < len(rooms[roomIndex][0]) and y < len(rooms[roomIndex]):
							playerX[roomIndex] = x
							playerY[roomIndex] = y
							numOfPlayers[roomIndex] += 1
						elif numOfPlayers[roomIndex] == 1:
							x = event.pos[0] // tileSize
							y = event.pos[1] // tileSize
							if playerX[roomIndex] == x and playerY[roomIndex] == y:
								numOfPlayers[roomIndex] -= 1
								playerX[roomIndex] = -1
								playerY[roomIndex] = -1
					elif tileNum > 0 and tileNum <= len(inventorySprites)-1:
						if x < len(rooms[roomIndex][0]) and y < len(rooms[roomIndex]) and rooms[roomIndex][y][x] != 2 and rooms[roomIndex][y][x] != 0:
							if tileNum == 1:
								if [tileNum,x,y] in itemsOnGround[roomIndex]:itemsOnGround[roomIndex].remove([tileNum,x,y])
								else:itemsOnGround[roomIndex].append([tileNum,x,y])
							elif tileNum == 2:
								doorPos = (x,y)
							elif tileNum == 3:
								if rooms[roomIndex][y][x] != 2 and rooms[roomIndex][y][x] != 3:
									if [4,x,y] in itemsOnGround[roomIndex]:itemsOnGround[roomIndex].remove([4,x,y])
									else:itemsOnGround[roomIndex].append([4,x,y])

		elif event.type == pygame.MOUSEBUTTONUP:
			if event.button == 1: mouseLeftClicked = False
			elif event.button == 3:
				if tileNum == 2:
					if [doorPos, (event.pos[0]//tileSize,event.pos[1]//tileSize), doorLocked] in doors[roomIndex]:doors[roomIndex].remove([doorPos, (event.pos[0]//tileSize,event.pos[1]//tileSize), doorLocked])
					else:doors[roomIndex].append([doorPos, (event.pos[0]//tileSize,event.pos[1]//tileSize), doorLocked])
	clock.tick(FPS)
	drawMap()

	if not playing:
		if mouseLeftClicked:
			pos = pygame.mouse.get_pos()
			x = pos[0] // tileSize
			y = pos[1] // tileSize
			if x < len(rooms[roomIndex][0]) and y < len(rooms[roomIndex]):
				if rooms[roomIndex][y][x] == 0 and tileNum != 0:rooms[roomIndex][y][x] = tileNum
				elif rooms[roomIndex][y][x] != 0 and tileNum == 0:rooms[roomIndex][y][x] = tileNum

	else:
		keys = pygame.key.get_pressed()
		# print(keys[pygame.K_RIGHT])
		if keys[pygame.K_RIGHT]:
			if playerX[roomIndex] < len(rooms[roomIndex][0]) - 1:
				if rooms[roomIndex][playerY[roomIndex]][playerX[roomIndex]+1] == 1 and not boatEnabled[roomIndex]:
					playerX[roomIndex] += 1
				elif rooms[roomIndex][playerY[roomIndex]][playerX[roomIndex]+1] == 3 and boatEnabled[roomIndex]:
					playerX[roomIndex] += 1
				elif rooms[roomIndex][playerY[roomIndex]][playerX[roomIndex]+1] == 4:
					playerX[roomIndex] += 1
					gameWon = True

		if keys[pygame.K_LEFT]:
			if playerX[roomIndex] > 0:
				if rooms[roomIndex][playerY[roomIndex]][playerX[roomIndex]-1] == 1 and not boatEnabled[roomIndex]:
					playerX[roomIndex] -= 1
				elif rooms[roomIndex][playerY[roomIndex]][playerX[roomIndex]-1] == 3 and boatEnabled[roomIndex]:
					playerX[roomIndex] -= 1
				elif rooms[roomIndex][playerY[roomIndex]][playerX[roomIndex]-1] == 4:
					playerX[roomIndex] -= 1
					gameWon = True

		if keys[pygame.K_DOWN]:
			if playerY[roomIndex] < len(rooms[roomIndex]) - 1:
				if rooms[roomIndex][playerY[roomIndex]+1][playerX[roomIndex]] == 1 and not boatEnabled[roomIndex]:
					playerY[roomIndex] += 1
				elif rooms[roomIndex][playerY[roomIndex]+1][playerX[roomIndex]] == 3 and boatEnabled[roomIndex]:
					playerY[roomIndex] += 1
				elif rooms[roomIndex][playerY[roomIndex]+1][playerX[roomIndex]] == 4:
					playerY[roomIndex] += 1
					gameWon = True

		if keys[pygame.K_UP]:
			if playerY[roomIndex] > 0:
				if rooms[roomIndex][playerY[roomIndex]-1][playerX[roomIndex]] == 1 and not boatEnabled[roomIndex]:
					playerY[roomIndex] -= 1
				elif rooms[roomIndex][playerY[roomIndex]-1][playerX[roomIndex]] == 3 and boatEnabled[roomIndex]:
					playerY[roomIndex] -= 1
				elif rooms[roomIndex][playerY[roomIndex]-1][playerX[roomIndex]] == 4:
					playerY[roomIndex] -= 1
					gameWon = True
		if gameWon:
			roomIndex += 1
			if roomIndex < len(rooms):
				gameWon = False
			else:run = False
		else:
			pickUp()
			goThroughDoors()

pygame.quit()