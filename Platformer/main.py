from data.engine import Entity, load_image, load_map
import pygame
from pygame.locals import *
pygame.init()

clock = pygame.time.Clock()

WIN_SIZE = (600, 400)
WIN = pygame.display.set_mode(WIN_SIZE, 0, 32)
screen = pygame.Surface((WIN_SIZE[0]/2, WIN_SIZE[1]/2))

sprite_size = 16
player_xspeed = 2
player_yspeed = 0
scroll = [0,0]
air_time = 0
scroll_offset = 50
scroll_points = [WIN_SIZE[0]//2-scroll_offset, WIN_SIZE[1]//2-scroll_offset]
moving_dir = {"right":False, "left":False}

player_rect, player_img = load_image("player", (255,255,255), True)
sprites = [player_img, load_image("dirt"), load_image("grass")]

background_objects = [[0.25,[120,10,70,400]],[0.25,[280,30,40,400]],[0.5,[30,40,40,400]],[0.5,[130,90,100,400]],[0.5,[300,80,120,400]]]

player_rect.x = 100
player = Entity(player_rect, player_img, True)
player.load_all_animations(idle="player\\idle", run="player\\run")

game_map = load_map("data\\map.txt")

run = True
while run:
	screen.fill((144,244,255))

	pygame.draw.rect(screen,(7,80,75),pygame.Rect(0,100,300,100))
	for background_object in background_objects:
		obj_rect = pygame.Rect(background_object[1][0]-scroll[0]*background_object[0],background_object[1][1]-scroll[1]*background_object[0],background_object[1][2],background_object[1][3])
		if background_object[0] == 0.5:pygame.draw.rect(screen,(14,222,150),obj_rect)
		else:pygame.draw.rect(screen,(9,91,85),obj_rect)

	tile_rects = []
	for y in range(len(game_map)):
		for x in range(len(game_map[y])):
			if game_map[y][x] != 0:
				screen.blit(sprites[game_map[y][x]], (x*sprite_size, y*sprite_size-scroll[1]))
				tile_rects.append(pygame.Rect(x*sprite_size, y*sprite_size-scroll[1], sprite_size, sprite_size))

	player_move = [0,0]
	if moving_dir["right"]:
		player_move[0] += player_xspeed
		player.change_animation_action("run", False)
	elif moving_dir["left"]:
		player_move[0] -= player_xspeed
		player.change_animation_action("run", True)
	else:player.change_animation_action("idle")
	player_move[1] += player_yspeed
	player_yspeed += 0.2
	if player_yspeed > 2:player_yspeed = 2

	collision_type = player.move(player_move, tile_rects)
	if collision_type["bottom"]:
		player_move[1] = 0
		air_time = 0
	else:air_time += 1
	if collision_type["top"]:player_yspeed = 1

	# if not collision_type["right"] and moving_dir["right"] and self.image_pos[0] > scroll_points[0]:
	# 	self.image_pos[0]


	player.animate(screen)
	if player.rect.y > WIN_SIZE[1]//2: player.rect.y = 0

	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:run = False
			if event.key == K_RIGHT:moving_dir["right"] = True
			if event.key == K_LEFT:moving_dir["left"] = True
			if event.key == K_UP and air_time < 6:player_yspeed = -5

		elif event.type == KEYUP:
			if event.key == K_RIGHT:moving_dir["right"] = False
			if event.key == K_LEFT:moving_dir["left"] = False

	WIN.blit(pygame.transform.scale(screen, WIN_SIZE), (0,0))
	pygame.display.update()
	clock.tick(60)

pygame.quit()