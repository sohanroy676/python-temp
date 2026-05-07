from globals import *

def startFill(mousePos):
	x,y = (mousePos[0]//spriteSize),(mousePos[1]//spriteSize)
	if erasing:
		for i in getSpritesAtPos((x,y), mapList):mapList[i[0]].remove(i[1])
		tilenumMap[y][x] = 0
	elif drawingMode == "tilenum":
		if tilenum == 8:tilenumMap[y][x] = [8, warpID]
		else:tilenumMap[y][x] = tilenum
	elif spriteGroup not in getSpriteGroupsAtPos((x,y), mapList):mapList[layer].append([spriteGroup, index,(x,y)])

def getSpritesAtPos(pos, map_):
	spritesPos = []
	for i in map_["fg"]:
		if i[2] == pos:spritesPos.append(i)
	for i in map_["bg"]:
		if i[2] == pos:spritesPos.append(i)
	return spritesPos

def getSpriteGroupsAtPos(pos, map_):
	spriteGroups = []
	for i in map_["fg"]:
		if i[2] == pos:spriteGroups.append(["fg", i[0]])
	for i in map_["bg"]:
		if i[2] == pos:spriteGroups.append(["bg", i[0]])
	return spriteGroups

def saveMap(name, map_):
	mapStr = tileStr = ''
	for layer in map_:
		for i in range(len(map_[layer])):
			if i < len(map_[layer])-1:seperator = ';'
			else:seperator = '\n'
			mapStr += f"{map_[layer][i][0]},{map_[layer][i][1]},{map_[layer][i][2][0]},{map_[layer][i][2][1]}{seperator}"

	for i in range(len(tilenumMap)):
		for j in range(len(tilenumMap[i])):
			
			if i == len(tilenumMap)-1 and j == len(tilenumMap[i])-1:seperator = ''
			elif j == len(tilenumMap[i])-1:seperator = ';'
			else:seperator = ','

			if isinstance(tilenumMap[i][j], list):
				num = tilenumMap[i][j]
				num = f"{num[0]}|{num[1]}"
			else:num = tilenumMap[i][j]
			tileStr += f"{tilenumMap[i][j]}{seperator}"

	with open(f"data\\maps\\{name}.txt", 'w') as f:
		f.write(mapStr + tileStr)
		f.close()

def makeObject(name, startingPos, map_):
	dims = objDims[name]
	if dims[0] == 0:
		for i in range(dims[1]):
			if i == 0:map_['fg'].append([name, i, (startingPos[0], startingPos[1])])
			else:map_['bg'].append([name, i, (startingPos[0], startingPos[1]+i)])
	elif dims[1] == 0:
		for i in range(dims[0]):
			map_['bg'].append([name, i, (startingPos[0]+i, startingPos[1])])
	else:
		spriteIndex = 0
		for i in range(dims[1]):
			for j in range(dims[0]):
				if i == 0:map_['fg'].append([name, spriteIndex, (startingPos[0]+j, startingPos[1])])
				else:map_['bg'].append([name, spriteIndex, (startingPos[0]+j, startingPos[1]+i)])
				spriteIndex += 1

def changeGroup():
	global row, col, index, spriteGroup
	tempGroup = promptQuestion("Enter group name").lower()
	if tempGroup in sprites:
		spriteGroup = tempGroup
		if index >= len(sprites[spriteGroup]):index = len(sprites[spriteGroup])-1
		if spriteGroup == "trees" or spriteGroup == "fences" or spriteGroup == "water" or spriteGroup == "grass":row = col = 3
		elif spriteGroup == "bridges" or spriteGroup == "paths": row = col = 5
	else: promptQuestion("Couldn't find group")

def debugInfo():
	if drawingMode == "map":
		displayText(f"{spriteGroup}: {str(index)}; {layer}", 10, (0,0))
		for i in range(len(sprites[spriteGroup])):
			WIN.blit(sprites[spriteGroup][i], (WIN.get_width()-(col*16)+((i%col)*16), (i//row)*16))
	else:
		displayText(str(tilenum), 10, (0,0))
		pygame.draw.rect(WIN, (255,0,0), (WIN.get_width()-spriteSize, 0, spriteSize, spriteSize))
		displayText('0', 15, (WIN.get_width()-spriteSize+4, 2))
		for i in range(1,7):
			pygame.draw.rect(WIN, (0,255,0), (WIN.get_width()-spriteSize, i*spriteSize, spriteSize, spriteSize))
			displayText(str(i), 15, (WIN.get_width()-spriteSize+4, i*spriteSize+2))
		for i in range(7,11):
			pygame.draw.rect(WIN, (0,0,255), (WIN.get_width()-spriteSize, i*spriteSize, spriteSize, spriteSize))
			displayText(str(i), 15, (WIN.get_width()-spriteSize+4, i*spriteSize+2))
		for i in range(len(tilenumMap)):
			for j in range(len(tilenumMap[i])):
				if tilenumMap[i][j] != 0 and tilenumMap[i][j] == tilenum:
					displayText(str(tilenumMap[i][j]), 15, (j*spriteSize+4, i*spriteSize+2))
				elif isinstance(tilenumMap[i][j], list) and tilenumMap[i][j][0] == tilenum:
					displayText(str(tilenumMap[i][j][0]), 15, (j*spriteSize+4, i*spriteSize+2))

def saveWarp(map_, pos, scroll, dir_):
	with open("data\\warps.txt", 'a') as f:
		f.write(f"\n{map_};{pos};{scroll};{dir_}")
		f.close()

with open("data\\warps.txt") as f:warpID = len(f.read().split('\n'))-1

spriteGroup = "paths"
objectName = "pokemart"
drawingMode = "map"
layer = "bg"
mapLen = 3
tilenum = 0
maxTilenum = 10
erasing = buildBuilding = False
index = 0
mouseDown = False

run = True
while run:
	for event in pygame.event.get():
		if event.type == QUIT: run = False
		elif event.type == MOUSEBUTTONDOWN:
			if event.button == 1:mouseDown = True
			elif event.button == 3:
				if objectName != None:
					pos = pygame.mouse.get_pos()
					pos = [(pos[0]//spriteSize), (pos[1]//spriteSize)]
					makeObject(objectName, pos, mapList)

		elif event.type == MOUSEBUTTONUP:mouseDown = False

		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE: run = False
			elif event.key == K_a:mouseDown = not mouseDown
			elif event.key == K_c:
				command = promptQuestion("Enter command").lower()
				if command == "select group" or command == "sg":changeGroup()
				elif command == "fill"  or command == "f":
					for i in range((WIN.get_width()-(col*spriteSize))//spriteSize):
						for j in range(WIN.get_height()//spriteSize):
							pos = (i, j)
							mapList[layer].append([spriteGroup, index, pos])
				elif command == "save" or command == "s":
					name = promptQuestion("Enter File Name")
					saveMap(name, mapList)
				elif command == "load" or command == "l":
					name = promptQuestion("Enter File Name")
					mapList, tilenumMap = loadMap(name)
				elif command == "select object" or command == "so":objectName = promptQuestion("Enter Object Name")
				elif command == "clear" or command == "c":mapList, tilenumMap = {'fg':[], 'bg':[]}, [[0 for i in range(WIN.get_width()//spriteSize)] for i in range(WIN.get_height()//spriteSize)]
				elif command == "change layer" or command == "cl":layer = 'fg' if layer == 'bg' else 'bg'
				elif command == "change mode" or command == "cm":
					print(drawingMode)
					if drawingMode == "map":
						print(1)
						drawingMode = "tilenum"
						row = col = 1
					else:
						drawingMode = "map"
						if spriteGroup == "trees" or spriteGroup == "fences" or spriteGroup == "water" or spriteGroup == "grass":row = col = 3
						elif spriteGroup == "bridges" or spriteGroup == "paths": row = col = 5
				else:msgBox.displayText("Unknown command", (50, 500))
			elif event.key == K_e:erasing = not erasing
			elif event.unicode in "1234567890" and drawingMode == "tilenum":
				tilenum = int(event.unicode)
				if event.unicode == '8':
					map_ = promptQuestion("Enter File Name")
					pos = promptQuestion("Enter Player Pos").strip()
					scroll = promptQuestion("Enter Scroll value").strip()
					dir_ = promptQuestion("Enter the dir").strip()
					warpID += 1
					saveWarp(map_, pos, scroll, dir_)

	clock.tick(60)
	if mouseDown:
		pos = pygame.mouse.get_pos()
		if pos[0] < WIN.get_width()-(col*spriteSize):startFill(pos)
		elif drawingMode == "map":
			startingPos = WIN.get_width()-(col*spriteSize)
			pos = [(pos[0]-startingPos)//spriteSize, pos[1]//spriteSize]
			tempIndex = (pos[0])+(pos[1]*row)
			if tempIndex < len(sprites[spriteGroup]):index = tempIndex
		elif drawingMode == "tilenum":
			if pos[1]//spriteSize <= maxTilenum and pos[0] > WIN.get_width()-spriteSize:
				tilenum = pos[1]//spriteSize
				if tilenum == 8:
					map_ = promptQuestion("Enter File Name")
					pos = promptQuestion("Enter Player Pos").strip()
					scroll = promptQuestion("Enter Scroll value").strip()
					dir_ = promptQuestion("Enter the dir").strip()
					warpID += 1
					saveWarp(map_, pos, scroll, dir_)
	
	displayMap(mapList)
	debugInfo()
	pygame.display.update()

pygame.quit()