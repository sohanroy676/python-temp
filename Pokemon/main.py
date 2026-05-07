from globals import *
from player import Player
import pygame
pygame.init()


player = Player([WINSIZE[0]//(spriteSize*2),WINSIZE[1]//(spriteSize*2)])
player.mapList, player.tilenumMap = loadMap("warpTest")

moveDir = [0,0]
scroll = [0,0]

time = 0

defaultDelay = 0
delay = defaultDelay

run = True
while run:
	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:run = False
	keys = pygame.key.get_pressed()

	if keys[K_UP]:moveDir = [0, -1]
	elif keys[K_DOWN]:moveDir = [0, 1]
	elif keys[K_RIGHT]:moveDir = [1, 0]
	elif keys[K_LEFT]:moveDir = [-1, 0]
	else:moveDir = [0, 0]

	if keys[K_x] and not player.surfing:
		delay = 400
		player.running = True
	elif keys[K_c]:
		delay = defaultDelay
		player.surfing = True
	else:
		delay = defaultDelay
		player.running = False
		player.surfing = False

	time += 1
	if time > delay:
		time = 0
		player.move(moveDir, True)

	displayMap(player=player)
	pygame.display.update()
	
pygame.quit()
sys.exit()