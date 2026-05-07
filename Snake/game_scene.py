import pygame, random
from pygame.locals import *
pygame.init()

WIDTH = 576
HEIGHT = 512
CAPTION = "Snake"
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(CAPTION)

class Cube:
	size = 32
	instances = []
	bodies = []
	boundries = []
	positions = set()
	colors = {"body":(255,255,255), "head":(63,127,255), "boundry":(255,127,63)}
	def __init__(self, pos, dir_, type_="body"):
		self.pos = pos
		self.type = type_
		self.dir = dir_
		self.color = Cube.colors[self.type]
		Cube.positions.add(self.pos)
		Cube.instances.append(self)
		self.turnPoints = {}
		if self.type == "body":Cube.bodies.append(self)
		elif self.type == "boundry":Cube.boundries.append(self)

	def move(self):
		if self.pos in self.turnPoints:self.dir = self.turnPoints.pop(self.pos)
		self.pos = tuple([self.pos[i]+self.dir[i] for i in range(2)])
		pos = list(self.pos)
		if pos[0] < 0:pos[0] = (WIDTH//Cube.size)-1
		if pos[1] < 0:pos[1] = (HEIGHT//Cube.size)-1
		if pos[0] > (WIDTH//Cube.size)-1:pos[0] = 0
		if pos[1] > (HEIGHT//Cube.size)-1:pos[1] = 0
		self.pos = tuple(pos)

	def moveAll(snake):
		for cube in Cube.bodies:
			cube.move()
		snake.move()
		Cube.updatePositions()

	def draw(self):
		pygame.draw.rect(WIN, self.color, (self.pos[0]*Cube.size, self.pos[1]*Cube.size, Cube.size, Cube.size))

	def drawAll():
		for cube in Cube.instances:cube.draw()

	def updatePositions():
		Cube.positions = set()
		for cube in Cube.instances:
			Cube.positions.add(cube.pos)

	def getCollide():
		if len(Cube.positions) < len(Cube.bodies) + len(Cube.boundries) + 1: #'1' for the head
			return True
		return False

	def removeInstances():
		instances = []
		bodies = []
		boundries = []
		positions = set()

class Snake(Cube):
	def __init__(self, pos, dir_, moveDuration=200):
		super().__init__(pos, dir_, "head")
		self.time = 0
		self.duration = 200
		self.score = 0
		self.generatefood()

	def generatefood(self):
		foodx = random.randrange(0, WIDTH//Cube.size)
		foody = random.randrange(0, HEIGHT//Cube.size)
		while (foodx, foody) in Cube.positions:
			foodx = random.randrange(0, WIDTH//Cube.size)
			foody = random.randrange(0, HEIGHT//Cube.size)
		self.food = (foodx, foody)

	def addBody(self):
		if len(Cube.bodies) > 0:
			pos = Cube.bodies[-1].pos[:]
			dir_ = Cube.bodies[-1].dir[:]
			pos = tuple([pos[i]+(dir_[i]*-1) for i in range(2)])
			turnPoints = Cube.bodies[-1].turnPoints
		else:
			pos = self.pos[:]
			dir_ = self.dir[:]
			pos = tuple([pos[i]+(dir_[i]*-1) for i in range(2)])
			turnPoints = self.turnPoints

		inst = Cube(pos, dir_)
		inst.turnPoints = {pos:dir_ for pos, dir_ in turnPoints.items()}

	def addTurnPoint(self, dir_):
		self.turnPoints[self.pos] = dir_
		for cube in Cube.bodies:
			cube.turnPoints[self.pos] = dir_

	def moveSnake(self):
		self.time += 1
		if self.time > self.duration:
			Cube.moveAll(self)
			self.time = 0

	def eatFood(self):
		if self.pos == self.food:
			self.score += 1
			self.generatefood()
			self.addBody()

def draw(snake):
	WIN.fill((0,0,0))
	Cube.drawAll()
	pygame.draw.rect(WIN, (0,255,0), (snake.food[0]*Cube.size, snake.food[1]*Cube.size, Cube.size, Cube.size))
	# displayText(str(snake.score), 20, (0,0))
	pygame.display.update()

def generateBoundries():
	i = 0
	for y in [0, (HEIGHT//Cube.size)-1]:
		for x in range(WIDTH//Cube.size):
			i += 1
			if (x,y) not in Cube.positions:Cube((x,y), None, "boundry")
	for x in [0, (WIDTH//Cube.size)-1]:
		for y in range(1, (WIDTH//Cube.size)-1):
			i += 1
			if (x,y) not in Cube.positions:Cube((x,y), None, "boundry")

def displayText(text, size, pos, bg=(255,255,255), fg=(0,0,0), centerx=False, centery=False, returnRect=False):
	font = pygame.font.Font("freesansbold.ttf", size)
	text = font.render(text, True, fg, bg)
	textRect = text.get_rect()
	if centerx:textRect.centerx = pos[0]
	else:textRect.x = pos[0]
	if centery:textRect.centery = pos[1]
	else:textRect.y = pos[1]
	WIN.blit(text, textRect)
	if returnRect:return textRect

def gameScene(difficulty="Normal"):
	if difficulty != "Easy":generateBoundries()
	snake = Snake((WIDTH//(Cube.size*2), HEIGHT//(Cube.size*2)), [0, 1], 0)
	run = True
	while run:#Main loop
		for event in pygame.event.get():
			if event.type == QUIT:run = False

			elif event.type == KEYDOWN:
				if event.key == K_ESCAPE:run = False
				elif event.key == K_UP and snake.dir != [0,1]:snake.addTurnPoint([0, -1])
				elif event.key == K_DOWN and snake.dir != [0,-1]:snake.addTurnPoint([0, 1])
				elif event.key == K_LEFT and snake.dir != [1,0]:snake.addTurnPoint([-1, 0])
				elif event.key == K_RIGHT and snake.dir != [-1,0]:snake.addTurnPoint([1, 0])

		snake.moveSnake()

		if Cube.getCollide():run = False

		snake.eatFood()

		draw(snake)

	Cube.removeInstances()
	score = snake.score
	del snake
	return score

if __name__ == "__main__":
	gameScene()