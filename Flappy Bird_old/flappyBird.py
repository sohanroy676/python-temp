from random import randint
import pygame
pygame.init()

WIDTH = 450
HEIGHT = 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

playButton_img = pygame.image.load("D:\\Programming\\Python\\Flappy Bird_old\\playButton.png")#This image is 64x64
retryButton_img = pygame.image.load("D:\\Programming\\Python\\Flappy Bird_old\\retryButton.png")#This is also 40x40
pauseButton_img = pygame.image.load("D:\\Programming\\Python\\Flappy Bird_old\\pauseButton.png")#This also 40x40
title_img = pygame.image.load("D:\\Programming\\Python\\Flappy Bird_old\\title.png")#This image is 500x100

class Bird:
	jump = False
	jumpHeight = 75
	maxJumpPos = 0
	def __init__(self, color, width, height):
		self.color = color
		self.width = width
		self.height = height
		self.x = (WIDTH - self.width) // 2
		self.y = HEIGHT // 2
		self.grv = 10
		self.dir = 1

	def draw(self):
		self.hitbox = pygame.draw.rect(WIN, self.color, (self.x, self.y, self.width, self.height))
		pygame.display.update()

	def movement(self):
		if Bird.jump:
			if self.y >= Bird.maxJumpPos: self.dir = -1
			else:
				self.dir = 1
				Bird.jump = False
		self.y += self.grv * self.dir
		self.collision()

	def collision(self):
		global screenNo
		if self.y > HEIGHT:
			screenNo = 3

class Pipes:
	gapBTWPipes = 150
	spaceBTW = 200
	startingPosX = WIDTH - spaceBTW 
	def __init__(self, color, width):
		self.color = color
		self.width = width
		Pipes.startingPosX += Pipes.spaceBTW + self.width
		self.x = Pipes.startingPosX
		self.topY = 0
		self.bottomHeight = randint(100, HEIGHT-Pipes.gapBTWPipes-50)
		self.topHeight = HEIGHT - (self.bottomHeight + Pipes.gapBTWPipes) 
		self.bottomY = HEIGHT - self.bottomHeight

	def draw(self):
		self.hitbox1 = pygame.draw.rect(WIN, self.color, (self.x, self.topY, self.width, self.topHeight))
		self.hitbox2 = pygame.draw.rect(WIN, self.color, (self.x, self.bottomY, self.width, self.bottomHeight))
		pygame.display.update()

	def move(self):
		self.x -= 10
		if self.x + self.width < 0:
			self.x = WIDTH
			self.bottomHeight = randint(100, HEIGHT-Pipes.gapBTWPipes-50)
			self.topHeight = HEIGHT - (self.bottomHeight + Pipes.gapBTWPipes) 
			self.bottomY = HEIGHT - self.bottomHeight
		self.collision()

	def collision(self):
		global screenNo
		if self.hitbox1.colliderect(bird.hitbox) or self.hitbox2.colliderect(bird.hitbox):
			screenNo = 3

def startScreen():
	global playButton_hitbox
	WIN.blit(title_img, (0,0))
	playButton_hitbox = pygame.draw.circle(WIN, (0,0,0), (235,235),32) 
	WIN.blit(playButton_img, (200,200))
	pygame.display.update()

def gameScreen():
	global score, score_temp
	bird.draw()
	bird.movement()
	pipe1.draw()
	pipe2.draw()
	pipe1.move()
	pipe2.move()
	font = pygame.font.Font("freesansbold.ttf", 20)
	text = font.render(f"Score: {score}", True, (0,0,0), (255,255,255))
	textRect = text.get_rect()
	textRect.centerx = WIDTH // 2
	textRect.centery = textRect[3] // 2 + 10
	WIN.blit(text, textRect)
	pygame.display.update()
	score_temp += 0.05
	if score_temp > 1: 
		score_temp = 0
		score += 1

def pauseScreen():
	global playButton_hitbox
	bird.draw()
	pipe1.draw()
	pipe2.draw()
	playButton_hitbox = pygame.draw.circle(WIN, (0,0,0), (235,235),32) 
	WIN.blit(pauseButton_img, (200,200))
	pygame.display.update()

def gameOverScreen():
	global playButton_hitbox
	bird.draw()
	pipe1.draw()
	pipe2.draw()
	playButton_hitbox = pygame.draw.circle(WIN, (0,0,0), (235,235),32) 
	WIN.blit(retryButton_img, (200,200))
	pygame.display.update()

def resetGame():
	global score
	pipe1.x = 525
	pipe2.x = 800
	bird.y = HEIGHT//2
	score = 0

bird = Bird((255,255,255), 32, 32)
pipe1 = Pipes((255,255,255), 75)
pipe2 = Pipes((255,255,255), 75)
clock = pygame.time.Clock()
screenNo = 0
score = -1
score_temp = 0
run = True
while run:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			run = False
		elif event.type == pygame.KEYDOWN:
			if event.key == 32: #32 = Space key
				Bird.jump = True
				Bird.maxJumpPos = bird.y - Bird.jumpHeight
			elif event.key == 27: #27 = ESC key
				run = False
			elif event.key == 13: #13 = Start key
				if screenNo == 0: screenNo = 1
				elif screenNo == 1: screenNo = 2
				elif screenNo == 2: screenNo = 1
				elif screenNo == 3: 
					screenNo = 0
					resetGame()
			# print(event.key)
			
		elif event.type == pygame.MOUSEBUTTONDOWN:
			pos = pygame.mouse.get_pos()
			if screenNo == 0:
				if playButton_hitbox.collidepoint(pos) and event.button == 1:
					screenNo = 1
			# elif screenNo == 1:
				# if playButton_hitbox.collidepoint(pos) and event.button == 1:
					# screenNo = 2
			elif screenNo == 2:
				if playButton_hitbox.collidepoint(pos) and event.button == 1:
					screenNo = 1
			elif screenNo == 3:
				if playButton_hitbox.collidepoint(pos) and event.button == 1:
					screenNo = 0
					resetGame()

	clock.tick(30)
	pygame.time.delay(50)
	WIN.fill((0,0,0))
	
	if screenNo == 0:
		startScreen()
	elif screenNo == 1:
		gameScreen()
	elif screenNo == 2:
		pauseScreen()
	elif screenNo == 3:
		gameOverScreen()

pygame.quit()