from globals import *

class Player:
	dirs = ["down", "up", "left", "right"]
	def __init__(self, pos):
		self.layer = 0
		self.imgPos = [WINSIZE[0]//(spriteSize*2),WINSIZE[1]//(spriteSize*2)]
		self.pos = pos[:]
		self.state = "idle"
		self.dir = "down"
		self.img = self.loadAllSprites()
		self.animFrame = 0
		self.elevation = 1
		self.surfing = False
		self.running = False
		self.scroll = [0, 0]

	def draw(self, WIN):
		WIN.blit(self.img[self.state][self.dir][self.animFrame], ((self.imgPos[0]*16)+1, (self.imgPos[1]*16)-3))

	def getWalkableTiles(self):
		walkableTiles = [self.elevation, 6, 8]
		if self.surfing:walkableTiles.append(7)
		if self.tilenumMap[self.pos[1]][self.pos[0]] == 6:
			tiles = [1, 2, 3, 4, 5]
			tiles.remove(self.elevation)
			for i in tiles:walkableTiles.append(i)
		return walkableTiles

	def move(self, move, scroll=True):
		self.changeAnim(move)

		newPos = [self.pos[0]+move[0], self.pos[1]+move[1]]
		if not ((newPos[0] >= 0 and newPos[0] < len(self.tilenumMap[0]) and self.tilenumMap[newPos[1]][newPos[0]] in self.getWalkableTiles()) or (isinstance(self.tilenumMap[newPos[1]][newPos[0]], list) and self.tilenumMap[newPos[1]][newPos[0]][0] == 8)):return None
		if not ((newPos[1] >= 0 and newPos[1] < len(self.tilenumMap[0]) and self.tilenumMap[newPos[1]][newPos[0]] in self.getWalkableTiles()) or (isinstance(self.tilenumMap[newPos[1]][newPos[0]], list) and self.tilenumMap[newPos[1]][newPos[0]][0] == 8)):return None
		self.pos[0] += move[0]
		self.pos[1] += move[1]
		if scroll:
			self.scroll[0] += move[0]
			self.scroll[1] += move[1]

		if isinstance(self.tilenumMap[self.pos[1]][self.pos[0]], list) and self.tilenumMap[self.pos[1]][self.pos[0]][0] == 8:
			self.running = False

	def warp(self, warpID):
		self.mapList, self.pos, self.scroll, move = getWarpInfo(warpID)
		self.move(move, False)

	def getWarpInfo(self, warpID):
		map_, pos, dir_ = None, None, None
		with open("data\\warps.txt", 'r') as f:
			info = f.read().split('\n')[warpID-1]
			info = info.split(';')
			map_ = info[0]
			pos = strToList(info[1])
			scroll = strToList(info[2])
			dir_ = strToList(info[3])

		return map_, pos, scroll, dir_

	def changeAnim(self, move):
		if move[0] == -1:self.dir = "left"
		elif move[0] == 1:self.dir = "right"
		elif move[1] == -1:self.dir = "up"
		elif move[1] == 1:self.dir = "down"
		if move[0] == 0 and move[1] == 0:
			# self.state = "idle"
			self.animFrame = len(self.img[self.state][self.dir]) - 1
			return None
		if self.surfing:self.state = "surf"
		elif self.running:self.state = "run"
		else:self.state = "walk"
		self.animFrame += 1 
		self.animFrame %= len(self.img[self.state][self.dir])

	def loadAllSprites(self):
		images = {}
		for i in listdir("PlayerData\\res"):
			name = i[:-4]
			if name == "surf":size = [22, 15]
			else:size = [15, 20]
			images[name] = self.loadSprites(name, size)
		return images

	def loadSprites(self, name, size=[15,20]):
		filepath = f"PlayerData\\res\\{name}.png"
		images = loadSpritesheet(filepath, size, (255,255,255))
		cols = len(images) // 4

		imgs = {"down":[], "up":[], "left":[], "right":[]}

		for i in range(len(images)):
			imgs[Player.dirs[i//cols]].append(images[i])

		return imgs

def strToList(text):
	text = text[1].split(',')
	text = [int(text[0]), int(text[1])]
	return text