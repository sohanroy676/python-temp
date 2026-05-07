import pygame
from messagebox import MessageBox
pygame.init()

WIDTH = 700
HEIGHT = 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

# msgBox = MessageBox(WIN, "fast")
# msgBox.changeAttributes(baseTextSpeed=20)
# msgBox.addSpeedOptions("Very Fast", 20)
msgBox = MessageBox(WIN, "fast")
def mainloop():
	display = True
	run = True
	while run:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:run = False
		WIN.fill((0,0,0))

		if display:
			# text = ["Hello there I am Oak and welcome to the world of pokemon<n>In this world, ",
			# "people use their pokemon as pets or as companions<n>on their journeys. As for myself, I ",
			# "research pokemon as a Pokemon<n>Professor. I also start the journeys of many young trainers ",
			# "who<n>come to me by giving them their starter pokemon.<n>So, tell me a little about yourself."]
			# msgBox.displayText(''.join(text), (50, 400))
			text = "Can you tell me if the test messagebox is working properly?"
			# PlayerGender = msgBox.questionWithOptions(text, (50, 50), ["Boy", "Girl", "I Won't Reveal"], ansAbove=False)
			PlayerNickname = msgBox.questionWithText(text, (50,400))
			# msgBox.changeAttributes(fgColor=(0,0,0), bgColor=(255,255,255))
			# msgBox.displayText("What is your name?", (50, 400))
			display = False
		pygame.display.update()

try:mainloop()
except pygame.error:pygame.quit()
else:pygame.quit()