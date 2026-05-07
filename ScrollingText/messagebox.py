try:from ScrollingText.errors import *
except ModuleNotFoundError: from errors import *
import pygame
pygame.init()

class MessageBox:
	version = "0.4.2"
	attributes = ["baseTextSpeed","size","font","textSpeed", "fgColor", "bgColor", "imageAsBg", "xLoc"]
	__alphaNums = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ 1234567890.,_-+=!@#$%^&()[]{}';"
	__textSpeeds = {"SLOW":4, "MEDIUM":9, "FAST":15}
	__xLocOptions = ["CENTER", "LEFT", "RIGHT"]
	__keyBinds = {"accept":pygame.K_z, "decline":pygame.K_x, "up":pygame.K_UP, "down":pygame.K_DOWN, "left":pygame.K_LEFT, "right":pygame.K_RIGHT}
	def __init__(self, WIN, textSpeed, font="freesansbold.ttf", size=20, fgColor=(255,255,255), bgColor=(0,0,0), imageAsBg=False, xLoc="LEFT", debug=False):
		if textSpeed.upper() in MessageBox.__textSpeeds:self.textSpeed = textSpeed.upper()
		else:self.textSpeed = "MEDIUM"
		self.WIN = WIN
		self.__font = font
		self.__size = size
		self.__baseTextSpeed = 2
		self.__fgColor = fgColor
		self.__bgColor = bgColor
		self.__imageAsBg = imageAsBg
		self.__maxSpeed = 20 if not debug else 1000
		self.font = pygame.font.Font(font, self.__size)
		self.__xLoc = xLoc if xLoc in MessageBox.__xLocOptions else InvalidValueError("xLoc", xLoc, MessageBox.__xLocOptions)

	def fillBg(self, *images):
		for i in images[0]:
			self.WIN.blit(i[0], i[1])
			pygame.display.update()

	def displayText(self, text, pos, images=[], question=False):
		pos = [i for i in pos]
		newText = text.split('<n>')
		displayedText = ['', '']
		index = 0
		for i in range(len(newText)):
			for j in range(len(newText[i])):
				self.checkForInput(checkForQuitOnly=True)
				if self.__imageAsBg:self.fillBg(images)
				else:self.WIN.fill(self.__bgColor)
				displayedText[index] += newText[i][j]
				self.WIN.blit(self.font.render(displayedText[0], True, self.__fgColor), pos)
				self.WIN.blit(self.font.render(displayedText[1], True, self.__fgColor), (pos[0], pos[1]+self.__size))
				pygame.display.update()
				pygame.time.delay(int(self.__baseTextSpeed/MessageBox.__textSpeeds[self.textSpeed]*100))
			index = 1
			if displayedText[1] != '':
				inputKey = self.checkForInput()
				if inputKey == "ACCEPT" or inputKey == "DECLINE":displayedText[0], displayedText[1] = displayedText[1], ''
		if question:
			if displayedText[1] != '':
				displayedText[0], displayedText[1] = displayedText[1], ''
				self.WIN.blit(self.font.render(displayedText[1], True, self.__fgColor), pos)
				pygame.display.update()
			return displayedText[0]
		self.checkForInput()

	def changeAttributes(self, *speedOptions, **kwargs):
		if "baseTextSpeed" in kwargs:self.__baseTextSpeed = self.__maxSpeed+1-kwargs["baseTextSpeed"] if kwargs["baseTextSpeed"] >= 0 and kwargs["baseTextSpeed"] <= self.__maxSpeed else InvalidValueError("baseTextSpeed", kwargs["baseTextSpeed"], self.__maxSpeed)
		if "size" in kwargs:
			self.__size = kwargs["size"]
			self.font = pygame.font.Font(self.__font, self.__size)
		if "font" in kwargs:
			self.__font = kwargs["font"]
			self.font = pygame.font.Font(self.__font, self.__size)
		if "fgColor" in kwargs: self.__fgColor = kwargs["fgColor"] if self.colorCheck(kwargs["fgColor"]) else InvalidColorError(kwargs["fgColor"])
		if "bgColor" in kwargs:self.__bgColor = kwargs["bgColor"] if self.colorCheck(kwargs["bgColor"]) else InvalidColorError(kwargs["bgColor"])
		if "textSpeed" in kwargs:self.textSpeed = kwargs["textSpeed"].upper() if kwargs["textSpeed"].upper() in MessageBox.__textSpeeds else NoOptionError(kwargs["textSpeed"].upper())
		if "xLoc" in kwargs:self.__xLoc = kwargs["xLoc"].upper() if kwargs["xLoc"].upper() in MessageBox.__xLocOptions else InvalidValueError("xLoc", kwargs["xLoc"].upper(), MessageBox.__xLocOptions)
		if "imageAsBg" in kwargs:self.__imageAsBg = True if kwargs["imageAsBg"] else False		
		if not any(attribute in MessageBox.attributes for attribute in kwargs) and len(kwargs) > 0:NoAttributesError(kwargs)
		for option in speedOptions:
			optionName, optionValue = option[0].upper(), option[1]
			if optionName in MessageBox.__textSpeeds:
				try:
					optionValue = int(optionValue)
					if optionValue > 0 and optionValue <= self.__maxSpeed:MessageBox.__textSpeeds[optionName] = optionValue
					else:InvalidValueError(optionName, optionValue)
				except ValueError:InvalidValueError(optionName, optionValue)
			else:NoOptionError(optionName)

	def addSpeedOptions(self, optionName, optionValue, changeTextSpeed=True):
		optionName = optionName.upper()
		if optionName not in MessageBox.__textSpeeds:
			if '=' in optionName: InvalidNameError(f"{optionName}")
			else:
				if isinstance(optionValue, float) and optionValue > 0 and optionValue <= self.__maxSpeed:MessageBox.__textSpeeds[optionName] = float(optionValue)
				elif isinstance(optionValue, int) and optionValue > 0 and optionValue <= self.__maxSpeed:MessageBox.__textSpeeds[optionName] = int(optionValue)
				else:InvalidValueError(optionName, optionValue)
		else: DuplicateOptionError(f"{optionName}")
		if changeTextSpeed:self.textSpeed = optionName.upper()

	def questionWithText(self, question, pos, images=[], ansAbove=True):
		question = self.displayText(question, pos, images=images, question=True)
		answer = ''
		xPos = pos[0]
		yPos = pos[1]
		while True:
			MessageBox.__keyBinds["accept"], MessageBox.__keyBinds["decline"] = pygame.K_RETURN, pygame.K_BACKSPACE
			inputKey = self.checkForInput()
			if inputKey == "ACCEPT":break
			elif inputKey == "DECLINE":answer = answer[:len(answer)-1]
			elif inputKey.lower() not in MessageBox.__keyBinds:answer += inputKey
			self.WIN.fill(self.__bgColor)
			if self.__imageAsBg: self.fillBg(images)
			self.WIN.blit(self.font.render(question, True, (255,255,255)), pos)
			yPos = pos[1] - self.__size if ansAbove else pos[1] + self.__size
			label = self.font.render(answer, True, self.__fgColor)
			labelRect = label.get_rect()
			if self.__xLoc != "LEFT": xPos = self.WIN.get_width()//2 - labelRect[2]//2 if self.__xLoc == "CENTER" else self.WIN.get_width() - (labelRect[2]+pos[0])
			if ansAbove:self.WIN.blit(label, (xPos, yPos))
			else:self.WIN.blit(label, (xPos, yPos))
			pygame.display.update()
		MessageBox.__keyBinds["accept"], MessageBox.__keyBinds["decline"] = pygame.K_z, pygame.K_x
		return answer

	def questionWithOptions(self, question, pos, options, images=[], ansAbove=True):
		question = self.displayText(question, pos, images=images, question=True)
		answer = 0
		rectWidth = 0
		xCoords = [0 for i in range(len(options))]
		while True:
			self.WIN.fill(self.__bgColor)
			if self.__imageAsBg: self.fillBg(images)
			self.WIN.blit(self.font.render(question, True, self.__fgColor), pos)
			for i in range(len(options)):
				yPos = pos[1]-self.__size*(len(options) - i) if ansAbove else pos[1]+self.__size*(i+1)
				label = self.font.render(options[i], True, self.__fgColor)
				if self.__xLoc == "LEFT": xPos = pos[0]
				elif self.__xLoc == "CENTER": xPos = self.WIN.get_width()//2 - label.get_rect()[2]//2
				else: xPos = self.WIN.get_width() - (label.get_rect()[2] + pos[0])
				rect = self.WIN.blit(label, (xPos, yPos))
				rectWidth = rect[2] if rect[2] > rectWidth else rectWidth
				xCoords[i] = xPos
			yPos = pos[1]-self.__size*(len(options) - answer) if ansAbove else pos[1]+self.__size*(answer+1)
			pygame.draw.rect(self.WIN, self.__fgColor, (min(xCoords), yPos, rectWidth, self.__size), 1)
			pygame.display.update()
			inputKey = self.checkForInput()
			if inputKey == "ACCEPT":break
			elif inputKey == "DECLINE" and len(options) == 2:
				answer = 1 if answer == 0 else 0
				break
			elif inputKey == "UP":answer = answer - 1 if answer-1>=0 else len(options)-1
			elif inputKey == "DOWN":answer = answer + 1 if answer+1<len(options) else 0
		return answer

	def checkForInput(self, checkForQuitOnly=False):
		key = ''
		if checkForQuitOnly:
			for event in pygame.event.get():
				if event.type == pygame.QUIT:pygame.quit()
		else:	
			while key == '':
				for event in pygame.event.get():
					if event.type == pygame.QUIT:pygame.quit()
					elif event.type == pygame.KEYDOWN:
						if event.key == MessageBox.__keyBinds["accept"]:key = "ACCEPT"
						elif event.key == MessageBox.__keyBinds["decline"]:key = "DECLINE"
						elif event.key == MessageBox.__keyBinds["up"]: key = "UP"
						elif event.key == MessageBox.__keyBinds["down"]: key = "DOWN"
						elif event.key == MessageBox.__keyBinds["right"]: key = "RIGHT"
						elif event.key == MessageBox.__keyBinds["left"]: key = "LEFT"
						else:
							if event.unicode in MessageBox.__alphaNums:return event.unicode
							else:InvalidKeyError(event.unicode)
		return key

	def colorCheck(self, color):
		if len(color) == 3:
			for i in color:
				if not (isinstance(i, int) and (i >= 0 and i <= 255)):return False
			return True
		return False
		
	def __repr__(self):
		return f"MESSAGE BOX, version: {MessageBox.version}.\n" + str({"__baseTextSpeed":self.__baseTextSpeed, "TextSpeed":self.textSpeed, "Font__size":self.__size, "fgColor":self.__fgColor, "bgColor":self.__bgColor, "SpeedOptions":MessageBox.__textSpeeds})
