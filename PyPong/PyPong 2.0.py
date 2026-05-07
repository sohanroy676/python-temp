import pygame
pygame.init()

WIDTH = 1000
HEIGHT = 500
CAPTION = "PyPong"
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(CAPTION)

class Player:
	speed = 20
	def __init__(self, x, y, width, height, playerNum):
		self.x = x
		self.y = y
		self.width = width
		self.height = height
		self.playerNum = playerNum
		self.dirX = 1
		self.dirY = 1
		if self.playerNum == 0:
			self.rectX = self.x + self.width - 1
			self.rectWidth = 1
		elif self.playerNum == 1:
			self.rectX = self.x
			self.rectWidth = 1
		else:
			self.rectX = self.x
			self.rectWidth = self.width

	def draw(self):
		pygame.draw.rect(WIN, (255,255,255), (self.x, self.y, self.width, self.height))
		self.rect = pygame.draw.rect(WIN, (255,255,255), (self.rectX, self.y, self.rectWidth, self.height))
		pygame.display.update()
		self.move()

	def move(self):
		keys = pygame.key.get_pressed()
		if self.playerNum == 1:
			if keys[pygame.K_UP]:
				self.y -= Player.speed
			if keys[pygame.K_DOWN]:
				self.y += Player.speed
		elif self.playerNum == 0:
			if keys[pygame.K_w]:
				self.y -= Player.speed
			if keys[pygame.K_s]:
				self.y += Player.speed
		else:
			self.x += Player.speed * self.dirX
			self.rectX = self.x
			self.y += Player.speed * self.dirY
			if self.rect.colliderect(player1.rect) or self.rect.colliderect(player2.rect):
				self.dirX *= -1
			if self.y+(Player.speed//2)*self.dirY < 0 or self.y+(Player.speed//2)*self.dirY > HEIGHT:
				self.dirY *= -1
			if self.x < 0 or self.x > WIDTH:
				self.x = WIDTH//2
				self.rectX = self.x
				self.y = HEIGHT//2

def drawText(text, x, y, fs, fg=(0,0,0), bg=(255,255,255), centerX=False, centerY=False, isButton=False):
	global buttons
	font = pygame.font.Font("freesansbold.ttf", fs)
	label = font.render(text, True, fg, bg)
	labelRect = label.get_rect()
	if centerX:labelRect.centerx = x
	else:labelRect[0] = x
	if centerY:labelRect.centery = y
	else:labelRect[1] = y
	if isButton:buttons[text] = labelRect
	WIN.blit(label, labelRect)
	pygame.display.update()

def startScreen():
	drawText("PYPONG", WIDTH//2, 25, 150, centerX=True, fg=(0,0,0), bg=(255,255,255))
	drawText("PLAY", WIDTH//2, HEIGHT//2, 50, centerX=True, centerY=True, fg=(0,0,0), bg=(255,255,255), isButton=True)
	drawText("OPTIONS", WIDTH//2, (HEIGHT//2)+75, 50, centerX=True, centerY=True, fg=(0,0,0), bg=(255,255,255), isButton=True)
	drawText("QUIT", WIDTH//2, (HEIGHT//2)+150, 50, centerX=True, centerY=True, fg=(0,0,0), bg=(255,255,255), isButton=True)

def optionScreen():
	drawText("BACK", 0, 0, 50, fg=(0,0,0), bg=(255,255,255), isButton=True)	

def gameScreen():
	WIN.fill((0,0,0))
	player1.draw()
	player2.draw()
	ball.draw()

player1 = Player(50, HEIGHT//2, 20, 100, 0)
player2 = Player(WIDTH-50, HEIGHT//2, 20, 100, 1)
ball = Player(WIDTH//2, HEIGHT//2, 20, 20, 2)
screen = 0
buttons = {}
clock = pygame.time.Clock()
run = True
while run:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			run = False
		elif event.type == pygame.MOUSEBUTTONDOWN:
			if screen == 0:
				if buttons["PLAY"].collidepoint(event.pos) and event.button == 1: 
					screen = 1
					WIN.fill((0,0,0))
				elif buttons["OPTIONS"].collidepoint(event.pos) and event.button == 1: 
					screen = 2
					WIN.fill((0,0,0))
				elif buttons["QUIT"].collidepoint(event.pos) and event.button == 1: run = False
			elif screen == 1:
				pass
			elif screen == 2:
				if buttons["BACK"].collidepoint(event.pos) and event.button == 1: 
					screen = 0
					WIN.fill((0,0,0))

	clock.tick(30)
	if screen == 0:startScreen()
	elif screen == 1: gameScreen()
	elif screen == 2: optionScreen()

pygame.quit()