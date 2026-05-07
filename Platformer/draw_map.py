import pygame
from pygame.locals import *
pygame.init()

WIN_SIZE = (600, 400)
WIN = pygame.display.set_mode(WIN_SIZE, RESIZABLE)

brush_size = 16
drawing = False
erasaing = False

run = True
while run:
	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == MOUSEBUTTONDOWN:
			if event.button == 1: drawing = True
			elif event.button == 3: erasaing = not erasaing
		elif event.type == MOUSEBUTTONUP:
			if event.button == 1: drawing = False
		elif event.type == VIDEORESIZE:WIN = pygame.display.set_mode((event.w, event.h), RESIZABLE)
	
	if drawing:
		pos = pygame.mouse.get_pos()
		color = (0,0,0) if erasaing else (255,255,255)
		pygame.draw.circle(WIN, color, pos, brush_size)

	pygame.display.update()

pygame.quit()