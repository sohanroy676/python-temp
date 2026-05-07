#Importing Requirements
import pygame, sys
from pygame.locals import *
pygame.init()

class Console:
	'''
	This is the Console which can be used to display text and take text or key input.
	Its configations can be changed by changing the values in config.env file in this package.
	'''

	__renderableChars = " "#Characters that can be rendered on the console
	__keys = {}#Stores the values of the different keyboard keys

	#Initializing the Console
	def __init__(self, WIDTH, HEIGHT, font, size, fgColor, bgColor, chars, keys):
		self.WIN = pygame.display.set_mode((WIDTH,HEIGHT))
		self.__font = font
		self.__fontSize = size
		self.__fontPos = [0, 0]
		self.__fgColor = fgColor
		self.__bgColor = bgColor
		self.pyFont = pygame.font.Font(self.__font, self.__fontSize)
		self.WIN.fill(self.__bgColor)
		pygame.display.update()
		self.__defaults = {"font":font, "size":size, "fgColor":fgColor, "bgColor":bgColor}
		Console.__renderableChars += chars if Console.__renderableChars == " " else ""
		Console.__keys = keys

	#Function for rendering the text on the console
	def __render(self, *texts, endln=False, changex=True):
		texts = self.__makeText(texts, endln)
		for i in texts:

			self.__correctFontPos()
			
			pyText = self.pyFont.render(i, True, (self.__fgColor))
			self.WIN.blit(pyText, self.__fontPos)
			pygame.display.update()
			
			self.__fontPos[1] += self.__fontSize

		if changex:self.__fontPos[0] += pyText.get_width()
		if not endln:self.__fontPos[1] -= self.__fontSize
		else:self.__fontPos[0] = 0

	#Corrects the font y position when it is beyond the Console height
	def __correctFontPos(self):
		if self.__fontPos[1] > self.WIN.get_height():
			self.__fontPos[1] = 0
			self.WIN.fill(self.__bgColor)
			pygame.display.update()

	#Convers a bunch of texts in a list with proper sequence and new lines
	def __makeText(self, texts, endln):
		text = []
		for i in texts:
			for j in str(i).split('\n'):text.append(str(j))
		if endln:text.append('')
		return text

	#Writes the text and goes to the next line
	def WriteLine(self, *texts):self.__render(*texts, endln=True)

	#Writes the text and remains at the same line
	def Write(self, *texts):self.__render(*texts, endln=False)

	#Writes some text starting from the same position
	def WriteAt(self, *texts, endln=False):
		startingPos = self.__fontPos[:]
		height = len(self.__makeText(texts, endln))*self.__fontSize
		pygame.draw.rect(self.WIN, self.__bgColor, (startingPos[0], startingPos[1], self.WIN.get_width(), height))
		if endln:self.WriteLine(*texts)
		else:self.Write(*texts)
		self.__fontPos = startingPos

	#Waits for a Keydown event and returns the key value
	def ReadKey(self):
		while True:
			for event in pygame.event.get():
				if event.type == QUIT:self.Quit()
				elif event.type == KEYDOWN:return event.key

	#Returns the first letter typed
	def Read(self):
		text = ''
		while not text:
			for event in pygame.event.get():
				if event.type == QUIT:self.Quit()
				elif event.type == KEYDOWN:
					text += event.unicode if event.unicode in Console.____renderableChars else ' '
		self.__render(text, endln=True)
		return text

	#Returns the text typed till the RETURN key is pressed
	def ReadLine(self):
		text = ''
		while True:
			for event in pygame.event.get():
				if event.type == QUIT:self.Quit()
				elif event.type == KEYDOWN:
					if event.key == K_RETURN:
						self.__fontPos[0] = 0
						self.__fontPos[1] += self.__fontSize
						self.__correctFontPos()
						return text
					elif event.key == K_BACKSPACE:text = text[:-1] if text != '' else ''
					elif event.unicode in Console.____renderableChars:text += event.unicode
			pygame.draw.rect(self.WIN, self.__bgColor, (self.__fontPos[0], self.__fontPos[1], self.WIN.get_width(), self.fontSize))
			self.__render(text, endln=False, changex=False)

	#Changes the font style, font size and font color of console
	def ChangeFont(self, **kwargs):
		if "font" in kwargs:self.font = kwargs["font"]
		if "size" in kwargs:self.__fontSize = kwargs["size"]
		if "color" in kwargs:self.__fgColor = kwargs["color"]
		self.pyFont = pygame.font.Font(self.__font, self.__fontSize)

	#Changes the background color of the Console
	def ChangeColor(self, color):
		if len(color) == 3:
			for i in color:
				if not (i >= 0 and i <= 255 and isinstance(i, int)):raise ValueError
			self.__bgColor = color
		else:raise ValueError

	#Gets the defaulf value of an attribute
	def Default(self, val):return self.__defaults[val]

	#Clears the Console
	def Clear(self):
		self.__fontPos = [0, 0]
		self.WIN.fill(self.__bgColor)
		pygame.display.update()

	#Returns the values of all the keys
	@property
	def Key(self):return {name:val for name, val in self.__keys.items()}

	#Closes the Console
	def Close(self):pygame.quit()

	#Stops the Console for the specified duration(in milliseconds)
	def Wait(self, time):pygame.time.wait(time)

	#Stops and Quits the Console
	def Quit(self):
		pygame.quit()
		sys.exit()