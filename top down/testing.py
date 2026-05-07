import sys
sys.path.append("G:\\python")
from ScrollingText import MessageBox 
import pygame
pygame.init()

WIN = pygame.display.set_mode((500,500))

images = [pygame.image.load("player1.png"), pygame.image.load("player1.png"), pygame.image.load("player1.png")]
positions = [(100, 50), (50, 100), (100, 100)]
imgWithPos = []
for i in range(len(images)):imgWithPos.append([images[i], positions[i]])
msgBox = MessageBox(WIN, "Fast", fgColor=(0,0,0))
display = True

run = True
while run:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:run = False

	WIN.fill((0,0,0))
	if display:
		msgBox.questionWithOptions("Are you a Boy or a Girl?", (50, 400), ["Boy", "Girl"], images=imgWithPos)
		display = False

	pygame.display.update()
pygame.quit()