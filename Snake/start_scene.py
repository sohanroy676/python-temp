import pygame
from pygame.locals import *
from os.path import isfile
pygame.init()

WIDTH = 576
HEIGHT = 512
CAPTION = "Snake"
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(CAPTION)

def startScene():
	def draw(score, highscore):
		WIN.fill((0,0,0))
		displayText("SNAKE", 75, (WIDTH//2,100), centerx=True)
		displayText("Easy", 50, (WIDTH//2, 250), centerx=True)
		displayText("Normal", 50, (WIDTH//2, 330), centerx=True)
		displayText(f"Score: {score}", 30, (WIDTH//2, 400), centerx=True)
		displayText(f"Highscore: {highscore}", 30, (WIDTH//2, 440), centerx=True)
		pygame.display.update()


	def getHighscore():
		highscore = 0
		if isfile("highscore.txt"):
			with open("highscore.txt", 'r') as f:
				highscore = int(f.read())
				f.close()
		return highscore

	def setHighscore(score):
		with open("highscore.txt", 'w') as f:
			f.write(str(score))
			f.close()

	from game_scene import gameScene, displayText
	easyRect = displayText("Easy", 50, (WIDTH//2, 250), centerx=True, returnRect=True)
	normalRect = displayText("Normal", 50, (WIDTH//2, 330), centerx=True, returnRect=True)
	score = 0
	highscore = getHighscore()
	run = True
	while run:#Main loop
		for event in pygame.event.get():
			if event.type == QUIT:run = False
			elif event.type == KEYDOWN:
				if event.key == K_ESCAPE:run = False
				elif event.key == K_e:
					score = gameScene("Easy")
					# if score > highscore:setHighscore(score)
					del gameScene
				elif event.key == K_n:
					score = gameScene("Normal")
					if score > highscore:setHighscore(score)
					highscore = score
					from game_scene import gameScene
			elif event.type == MOUSEBUTTONDOWN:
				pos = pygame.mouse.get_pos()
				if easyRect.collidepoint(pos):
					score = gameScene("Easy")
					# if score > highscore:setHighscore(score)
					del gameScene
					from game_scene import gameScene
				elif normalRect.collidepoint(pos):
					score = gameScene("Normal")
					if score > highscore:setHighscore(score)
					highscore = score
					del gameScene
					from game_scene import gameScene

		draw(score, highscore)

	pygame.quit()

# gameScene()
if __name__ == "__main__":startScene()