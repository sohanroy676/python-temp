from tgame import *

# from tgame import *
# import pygame
# pygame.init()

# WIDTH = 500
# HEIGHT = 500
# CAPTION = "Testing"
# WIN = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption(CAPTION)

# class Button:
# 	def __init__(self, surface, x, y, text, center=False, font=pygame.font.Font("freesansbold.ttf", 20), fg=(255,255,255), bg=(0,0,0)):
# 		self.surface = surface
# 		self.font = font
# 		self.fg = fg
# 		self.bg = bg
# 		self.text = self.font.render(text, True, (self.fg), (self.bg))
# 		self.rect = self.text.get_rect()
# 		if center:
# 			self.rect.centerx = x
# 			self.rect.centery = y
# 		else:
# 			self.rect[0] = x
# 			self.rect[1] = y
# 	def draw(self):
# 		self.surface.blit(self.text, self.rect)
# 		pygame.display.update()

# 	def getPressed(self, button=1):
# 		global run
# 		for event in pygame.event.get():
# 			if event.type == pygame.QUIT:
# 				run = False
# 			elif event.type == pygame.MOUSEBUTTONDOWN:
# 				if self.rect.collidepoint(event.pos) and event.button == button:
# 						return True
# 		return False

# button = Button(WIN, 250, 250, "Hello", center=True, fg=(0,0,0), bg=(255,255,255))
# run = True
# while run:
# 	for event in pygame.event.get():
# 		if event.type == pygame.QUIT:
# 			run = False

# 	button.draw()
# 	if button.getPressed():
# 		print(1)

# pygame.quit()



# import pygame
# import mymodule as mm

# class Button:
# 	"""This class helps you to make a button. You can add Text, font style, a command to be executed when you press the button
# 	The attributes are:"surface=pygame.surface", "coords=(x,y)", "text", "command=any function", "width=button width", "height=button height", "font=(fontStyle+ttf)", "bg=(red,green,blue)", "fg=(red,green,blue)", "size=fontSize"."""
# 	run = True
# 	def __init__(self, surface, coords, text, command, width=None, height=None, font="freesansbold.ttf", bg=(255,255,255), fg=(0,0,0), size=10):
# 		self.surface = surface
# 		self.x, self.y = coords
# 		self.text = text 
# 		self.command = command
# 		self.font = font
# 		self.bg = bg
# 		self.fg = fg
# 		self.size = size
# 		if len(self.text)<6: self.width = (len(self.text))*(self.size)
# 		else: self.width = (len(self.text)-1)*(self.size)
# 		self.height = self.size + 20
# 		self.textX = self.x+10
# 		self.textY = self.y+10
# 		if width != None: self.width = width
# 		if height != None: self.height = height

# 	def draw(self):
# 		self.hitbox = pygame.draw.rect(self.surface, self.bg, (self.x, self.y, self.width, self.height))
# 		self.fontStyle = pygame.font.Font(self.font,self.size)
# 		self.surface.blit((self.fontStyle.render(self.text,True,self.fg)),(self.textX, self.textY))
# 		pygame.display.update()

# 	def clicked(self):
# 		if Button.run:
# 			for event in pygame.event.get():
# 				if event.type == pygame.QUIT:
# 					Button.run = False

# 				elif event.type == pygame.MOUSEBUTTONDOWN:
# 					pos = pygame.mouse.get_pos()
# 					if self.hitbox.collidepoint(pos) and event.button == 1:
# 						self.command()

# 	def pack(self):
# 		self.draw()
# 		self.clicked()

# 	def config(self, surface=None, coords=None, text=None, command=None, width=None, height=None, font=None, bg=None, fg=None, size=None, textX=None, textY=None):
# 		if surface != None: self.surface = surface
# 		if coords != None:self.x, self.y = coords
# 		if text != None:self.text = text 
# 		if command != None:self.command = command
# 		if font != None:self.font = font
# 		if bg != None:self.bg = bg
# 		if fg != None:self.fg = fg
# 		if size != None:self.size = size
# 		if width != None:self.width = width
# 		if height != None:self.height = height
# 		if textX != None:self.textX = textX
# 		if textY != None:self.textY = textY

# """Functions for drawing a grid"""
# def drawGrid(surface, wid, rows):
# 	sizeBtwn = wid // rows
# 	x = 0
# 	y = 0
# 	for i in range(rows):
# 		x += sizeBtwn
# 		y += sizeBtwn
# 		pygame.draw.line(surface, (255,255,255), (x,0), (x,w))
# 		pygame.draw.line(surface, (255,255,255), (0,y), (w,y))

# def toInt(x):
# 	return mm.round(x)

# # """Testing:"""
# """remove '#' to test. And also this sentence.
# pygame.init()
# WIDTH = 300
# HEIGHT = 300
# WIN = pygame.display.set_mode((WIDTH, HEIGHT))

# run = True
# while run:
# 	for event in pygame.event.get():
# 		if event.type == pygame.QUIT:
# 			run = False
# 	b = Button(WIN, (0,0))

# 	pygame.display.update()
# pygame.quit()
# # """#Remove these as well