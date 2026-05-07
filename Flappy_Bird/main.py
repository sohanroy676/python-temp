from random import randint as rdi
from data.engine import Entity, load_image
import pygame
from pygame.locals import *
pygame.init()

clock = pygame.time.Clock()

WIN_SIZE = (640, 440)
WIN = pygame.display.set_mode(WIN_SIZE)

floor_rect, floor_img = load_image("floor", return_rect=True)
floor_rect.bottom = WIN_SIZE[1]

bg_decor_rect, bg_decor_img = load_image("bg_decor", (112, 197, 206), True)
bg_decor_rect.bottom = floor_rect.top

flappy_bird = Entity((WIN_SIZE[0]//2-40, 100, 75, 53), action="fly")
flappy_bird.load_all_animations(fly=["player\\fly", (255, 174, 201)])

pipe_bottom_img = load_image("pipe", (255, 255, 255))
pipe_top_img = load_image("pipe", (255, 255, 255), yflip=True)

starting_pos = [[WIN_SIZE[0]+(i*(pipe_bottom_img.get_rect()[0]+pipe_bottom_img.get_width()+50)), rdi(30, WIN_SIZE[1]//2+30)] for i in range(5)]
pipes = []
for i in starting_pos:
	pipes.pos(pygame.rect)

angle = 0
player_y_momuntum = 0
player_jump_height = 3
textx, testy = WIN_SIZE[0]//2-40, 100

run = False
while run:
	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == MOUSEBUTTONDOWN:
			angle = 30
			player_y_momuntum = -player_jump_height
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:run = False
			elif event.key == K_SPACE or event.key == K_UP:
				angle = 30
				player_y_momuntum = -player_jump_height

	WIN.fill((112,197,206))
	WIN.blit(bg_decor_img, bg_decor_rect)
	player_y_momuntum += 0.1
	# pipe1_bottom_rect.x -= 1 

	if player_y_momuntum > 1:angle = -30
	elif player_y_momuntum < 1:angle = 30
	
	rects = [pygame.Rect(floor_rect[0], floor_rect[1]+15, floor_rect[2], floor_rect[3]), pygame.Rect(WIN_SIZE[0]//2-60,-10,40, 6)]
	# rects.append(pygame.Rect(pipe1_bottom_rect[0]+35, pipe1_bottom_rect[1]+15, pipe1_bottom_rect[2]-35, pipe1_bottom_rect[3]))
	# WIN.blit(pipe_bottom_img, pipe1_bottom_rect)
	# for i in starting_pos
	collision_types = flappy_bird.move([0, player_y_momuntum], rects, only_ymovement=True)
	if collision_types["bottom"]:print(0)
	if collision_types["top"]:print(1)
	if collision_types["right"]:print(2)

	flappy_bird.change_animation_action(rotate_angle=angle)
	WIN.blit(floor_img, floor_rect)
	flappy_bird.animate(WIN)
	pygame.display.update()
	clock.tick(60)

pygame.quit()
#bg:112, 197, 206
#pink:255,174,201