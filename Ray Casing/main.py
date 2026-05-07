import pygame
from pygame.locals import *
from Boundry import *
from Ray import *
from Vector import *
from Particle import *
pygame.init()

WIDTH = 500
HEIGHT = 500
CAPTION = "Ray Tracing"
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(CAPTION)


def makeWalls():
	walls = np.array([])
	for i in range(5):
		x1 = np.random.randint(0, WIDTH)
		y1 = np.random.randint(0, HEIGHT)
		x2 = np.random.randint(0, WIDTH)
		y2 = np.random.randint(0, HEIGHT)
		walls = np.append(walls, Boundry(x1, y1, x2, y2))
	for i in [[0, 0, WIDTH, 0], [0, HEIGHT, WIDTH, HEIGHT], [0, 0, 0, HEIGHT], [0, WIDTH, WIDTH, HEIGHT]]:
		walls = np.append(walls, Boundry(i[0], i[1], i[2], i[3]))
	return walls

walls = makeWalls()

particle = Particle(100, 200, 90)
speed = 10

scene = np.array([])

firstPerson = True

rotation = 90
rotateAmt = 1

run = True
while run:#Main loop
	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:run = False
			elif event.key == K_w:walls = makeWalls()
			elif event.key == K_c:firstPerson = not firstPerson


	keys = pygame.key.get_pressed()
	left, middle, right = pygame.mouse.get_pressed()
	move = [0, 0]
	if keys[K_LEFT]:move[0] = -speed
	if keys[K_RIGHT]:move[0] = speed
	if keys[K_UP]:move[1] = -speed
	if keys[K_DOWN]:move[1] = speed
	if left:
		rotation -= rotateAmt
		particle.rotate(rotation)
	elif right:
		rotation += rotateAmt
		particle.rotate(rotation)

	WIN.fill((0,0,0))

	scene = particle.look(WIN, walls)

	if firstPerson:
		w = WIDTH / len(scene)

		for i in range(len(scene)):
			# color = map(scene[i], 0, WIDTH, 255, 0)
			# color = [127-scene[i] for i in range(3)]
			if scene[i] > 255:color = 0
			elif scene[i] > 127:color = scene[i] - 127
			elif scene[i] < 127:color = 127 + scene[i]
			color = [color for i in range(3)]
			# print(color, scene[i])
			h = HEIGHT * 60 / scene[i]
			pygame.draw.rect(WIN, color, (i*w, 0, w, h + HEIGHT/2))

	else:
		for wall in walls:
			wall.show(WIN)

		particle.show(WIN)

	pygame.display.update()

pygame.quit()
