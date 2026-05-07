import sys
sys.path.append("G:\\python")
import pygame
from pygame.locals import *
pygame.init()
from ScrollingText import MessageBox
from os import listdir
from os.path import isfile, join

def promptQuestion(question):return msgBox.questionWithText(question, (50, 500))

def displayText(text, size, pos):
	font = pygame.font.Font("freesansbold.ttf", size)
	WIN.blit(font.render(text, True, (255,255,255)), pos)

spriteSize = 16

def displayMap(mp=None, player=None, scroll=(0, 0)):
	if not mp:mp = player.mapList
	if player:scroll = player.scroll
	WIN.fill((0,0,0))
	for i in mp["bg"]:
		pos = ((i[2][0]-scroll[0])*spriteSize, (i[2][1]-scroll[1])*spriteSize)
		if pos[0] >= 0 and pos[0] < WINSIZE[0] and pos[1] >= 0 and pos[1] < WINSIZE[1]:
			WIN.blit(sprites[i[0]][i[1]], pos)
	if player != None and player.layer == 0: player.draw(WIN)
	for i in mp["fg"]:
		pos = ((i[2][0]-scroll[0])*spriteSize, (i[2][1]-scroll[1])*spriteSize)
		if pos[0] >= 0 and pos[0] < WINSIZE[0] and pos[1] >= 0 and pos[1] < WINSIZE[1]:WIN.blit(sprites[i[0]][i[1]], pos)
	if player != None and player.layer == 1: player.draw(WIN)

def loadImg(imgName, folder="Tiles\\", ext=".png"):return pygame.image.load(folder+imgName+ext).convert()

def loadSprites(filename, size=17, overallCK=(0,0,0)):return loadSpritesheet(filename, size, overallCK)

def loadMap(name):
	with open(f"data\\maps\\{name}.txt", 'r') as f:
		fg, bg, tile = f.read().split('\n')
		fg, bg, tile = fg.split(';'), bg.split(';'), tile.split(';')
		if fg == ['']:fg = []
		if bg == ['']:bg = []
		else:
			for i in range(len(fg)):
				mapAtIndex = fg[i].split(',')
				fg[i] = [mapAtIndex[0], int(mapAtIndex[1]), (int(mapAtIndex[2]), int(mapAtIndex[3]))]
			for i in range(len(bg)):
				mapAtIndex = bg[i].split(',')
				bg[i] = [mapAtIndex[0], int(mapAtIndex[1]), (int(mapAtIndex[2]), int(mapAtIndex[3]))]

		for i in range(len(tile)):
			tile[i] = tile[i].split(',')
			for j in range(len(tile[i])):
				if '|' in tile[i][j]:
					tile[i][j] = tile[i][j].split('|')
					tile[i][j] = [int(tile[i][j][0]), int(tile[i][j][1])]
				else:tile[i][j] = int(tile[i][j])

		return {'fg':fg, 'bg':bg}, tile

def loadAllTilemaps(scale, size=None):
	tilemaps = listdir("tilemaps\\"+str(scale))
	sprites = {}
	if size == None:size = [17*scale for i in range(len(tilemaps))]
	for i in range(len(tilemaps)):
		sprites[tilemaps[i][:-4]] = loadSprites(f"tilemaps\\{str(scale)}\\{tilemaps[i]}", size[i], (0,0,0))
	return sprites

def loadObjects(scale, size=None):
	objectNames = listdir("objects\\"+str(scale))
	objects = {}
	if size == None:size = [16*scale for i in range(len(objectNames))]
	for i in range(len(objectNames)):
		if '.' not in objectNames[i]:objectNames[i] += ".png"
		objects[objectNames[i][:-4]] = loadSprites(f"objects\\{str(scale)}\\{objectNames[i]}", size[i], (0,0,0))
	return objects

def loadSpritesheet(file, spriteSize, overallCK=None):
	spritesheet = pygame.image.load(file).convert()
	if isinstance(spriteSize, int):spriteSize = [spriteSize, spriteSize]
	images, i = [], 0
	for y in range(spritesheet.get_height()//spriteSize[1]):
		for x in range(spritesheet.get_width()//spriteSize[0]):
			surface = pygame.Surface(spriteSize)
			surface.blit(spritesheet, (-(x*spriteSize[0]), -(y*spriteSize[1])))
			if overallCK != None:surface.set_colorkey(overallCK)
			images.append(surface)
			i += 1
	return images

scale = 1
mapList = {"fg":[], "bg":[]}
row, col = 5,5
# if __name__ == "main":
WINSIZE = (15*spriteSize,10*spriteSize)
# else:
# WINSIZE = (40*spriteSize, 40*spriteSize)
WIN = pygame.display.set_mode(WINSIZE)
tilenumMap = [[0 for i in range(WIN.get_width()//spriteSize)] for j in range(WIN.get_height()//spriteSize)]
clock = pygame.time.Clock()
sprites = loadAllTilemaps(scale)
objects = loadObjects(scale)
for name, val in objects.items():sprites[name] = val
msgBox = MessageBox(WIN, "Fast")
layers = ["fg", "bg"]
objDims = {"pallethouse":[5,5], "smalltree":[0,3], "tree1":[2,3], "tree2":[3,4], "pokecenter":[5,5], "pokemart":[4,4]}
# mapList, tilenumMap = loadMap('a')
