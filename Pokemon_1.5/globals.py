import sys
sys.path.append("G:\\python")
import pygame
from pygame.locals import *
from ScrollingText import MessageBox
from os import listdir
pygame.init()

def promptQuestion(question):return msgBox.questionWithText(question, (50, 500))

def displayText(text, size, pos):
	font = pygame.font.Font("freesansbold.ttf", size)
	WIN.blit(font.render(text, True, (255,255,255)), pos)

def loadImg(imgName, folder="Tiles\\", ext=".png"):return pygame.image.load(folder+imgName+ext).convert()

def loadSprites(filename, size=17, overallCK=(0,0,0)):return loadSpritesheet(filename, size, overallCK)

def loadMap(name):
	with open(f"{name}.txt", 'r') as f:
		map_, tileMap = f.read().split('\n')
		map_, tileMap = map_.split(';'), tileMap.split(';')
		if map_ == ['']:map_ = []
		else:
			for i in range(len(map_)):
				mapAtIndex = map_[i].split(',')
				map_[i] = [mapAtIndex[0], int(mapAtIndex[1]), (int(mapAtIndex[2]), int(mapAtIndex[3]))]
		for i in range(len(tileMap)):
			tileMap[i] = tileMap[i].split(',')
			for j in range(len(tileMap[i])):
				tileMap[i][j] = int(tileMap[i][j])
		
	return map_, tileMap

def loadTilemaps(scale, size=None):
	tilemaps = listdir("tilemaps\\"+str(scale))
	sprites = {}
	if size == None:size = [baseSpriteSize*scale for i in range(len(tilemaps))]
	for i in range(len(tilemaps)):
		sprites[tilemaps[i][:-4]] = loadSprites(f"tilemaps\\{str(scale)}\\{tilemaps[i]}", size[i])
	return sprites

def loadObjects(scale):
	objectNames = listdir("objects\\"+str(scale))
	objects = {}
	size = [baseSpriteSize*scale for i in range(len(objectNames))]
	for i in range(len(objectNames)):
		objects[objectNames[i][:-4]] = loadSprites(f"objects\\{str(scale)}\\{objectNames[i]}", size[i])
	return objects

def loadSpritesheet(file, spriteSize, scale=1, colorkey=None, overallCK=None):
	spritesheet = pygame.image.load(file).convert() #Loading the spritesheet

	if isinstance(spriteSize, int):spriteSize = [spriteSize, spriteSize]
	if colorkey != None and isinstance(colorkey, int):colorkey = [colorkey]
	images, i = [], 0

	#Making the image surface
	for y in range(spritesheet.get_height()//spriteSize[1]):
		for x in range(spritesheet.get_width()//spriteSize[0]):
			surface = pygame.Surface([16, 16])
			surface.blit(spritesheet, (-(x*spriteSize[0]), -(y*spriteSize[1])))

			#Setting colorkey
			if colorkey != None:surface.set_colorkey(colorkey[i%len(colorkey)])
			elif overallCK != None:surface.set_colorkey(overallCK)

			images.append(surface)
			i += 1

	return images

baseSpriteSize = 16

def displayMap(mp, tilenumMap, spriteSize=baseSpriteSize):
	WIN.fill((0,0,0))
	for i in mp:WIN.blit(sprites[i[0]][i[1]], (i[2][0]*spriteSize, i[2][1]*spriteSize))
	if drawingMode == "map":
		for i in range(len(sprites[spriteGroup])):WIN.blit(pygame.transform.scale(sprites[spriteGroup][i], (16,16)), (WIN.get_width()-(col*16)+((i%col)*16), (i//row)*16))
	elif drawingMode == "tilenum":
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
				if tilenumMap[i][j] != -1:
					displayText(str(tilenumMap[i][j]), 15, (j*spriteSize+4, i*spriteSize+2))