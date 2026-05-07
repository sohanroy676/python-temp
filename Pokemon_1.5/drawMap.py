import pygame
from pygame.locals import *
from globals import *
pygame.init()

WIN = pygame.display.set_mode((500,500))

map_ = {"fg":[], "bg":[]}
sprites = loadTilemaps(1)
spriteGroup = "paths"

def debugInfo(cols, spriteSize):
	y = 0
	for i in range(len(sprites[spriteGroup])):
		WIN.blit(sprites[spriteGroup][i], ((i%cols)*spriteSize, y*spriteSize))
		if i % cols == 0:
			y += 1
	pygame.display.update()

run = True
while run:

	debugInfo(5, 16)

	for event in pygame.event.get():
		if event.type == QUIT:run = False

pygame.quit()