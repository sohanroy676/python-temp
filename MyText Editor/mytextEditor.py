import pygame, os
pygame.init()

SIDE = 600
WIN = pygame.display.set_mode((SIDE, SIDE))

def drawText():
	WIN.fill((0,0,0))
	# try:
	tempText = text[indexY][:indexX]
	# except Exception:
	# 	print(text[len(text) - 2])

	font = pygame.font.Font("freesansbold.ttf", 20)
	testText = font.render(tempText, True, (255,255,255))
	testText_rect = testText.get_rect()
	cursorX = testText_rect[2]
	cursorY = indexY * 20
	if cursorX > SIDE: 
		textX = (SIDE - cursorX)
		cursorX = SIDE
	else: textX = 0
	if indexY * 20 > SIDE-20:
		textY = SIDE - (indexY * 20)
		cursorY = SIDE - ((indexY * 20) - SIDE) - 20
	else: textY = 0
	for i in text:
		WIN.blit((font.render(i, True, (255,255,255))), (textX,textY))
		textY += 20
	if toggleCtrl: WIN.blit((font.render("CTRL", True, (255,255,255))), (0,475))
	if toggleShift: WIN.blit((font.render("SHIFT", True, (255,255,255))), (70,475))
	if toggleAlt: WIN.blit((font.render("ALT", True, (255,255,255))), (140,475))
	if toggleInsert: WIN.blit((font.render("|INSERT|", True, (255,255,255))), (210,475))
	pygame.draw.line(WIN, (255,255,255), (cursorX,cursorY), (cursorX, cursorY+20))
	pygame.display.update()

def changeKeyword(text, old, new):
	if old in text:
		text = text.split(old)
		text.insert(1, new)
		return ''.join(text)
	else: return text

def compile(text):
	saveText = text[:]
	saveText = ''.join(saveText)
	saveText = saveText.split(';')
	for i in range(len(saveText)):
		saveText[i] = changeKeyword(saveText[i], "using", "import")
		saveText[i] = changeKeyword(saveText[i], "++", "+= 1")
		saveText[i] = changeKeyword(saveText[i], "--", "-= 1")
		saveText[i] = changeKeyword(saveText[i], "{", ":\n")
		saveText[i] = changeKeyword(saveText[i], "}", '')
		saveText[i] = changeKeyword(saveText[i], "else if", "elif")
	with open("additional methods.py", 'r') as f: additionalText = f.readlines()
	for i in saveText: additionalText.append(i)
	saveText = additionalText[:]
	return saveText

if os.path.isfile("save.txt"):
	with open("save.txt", 'r+') as f:
		text = f.readlines()
else:
	text = ['']
tabSpace = "    "
indexX = 0
indexY = 0
y = 0
font = pygame.font.Font("freesansbold.ttf", 20)
toggleShift = False
toggleCtrl = False
toggleAlt = False
toggleInsert = False
run = True
saveText = ''
while run:
	for event in pygame.event.get():
		if event.type == pygame.QUIT: run = False

		elif event.type == pygame.KEYDOWN:
			if event.key == 8: #Backspace
				if indexX != 0:
					tempText = text[indexY]
					text[indexY] = tempText[:indexX-1] + tempText[indexX:]
					indexX -= 1

				elif indexY != 0:
					indexY -= 1
					indexX = len(text[indexY])
					tempText = text.pop((indexY + 1))
					text[indexY] += tempText

			elif event.key == 9: #Tab key
				tempText = list(text[indexY])
				tempText.insert(indexX, tabSpace)
				text[indexY] = ''.join(tempText)
				indexX += len(tabSpace)

			elif event.key == 13 or event.key == 271: #Enter key
				tempText = text[indexY][indexX:]
				text[indexY] = text[indexY][:indexX]
				indexY += 1
				indexX = 0
				text.insert(indexY, tempText)

			elif event.key == 27: #Escape key
				text = ['']
				indexY = 0
				indexX = 0

			elif event.key == 98 and toggleCtrl: #'b' key: Build(save and run) the file
				saveText = compile(text)
				with open("compile.py", 'w+') as f:
					for i in range(len(saveText) - 1):
						f.write(saveText[i] + '\n')
					f.write(saveText[len(saveText)-1])
					f.close()
					os.startfile("compile.py")

			elif event.key == 127: #Delete key
				tempText = text[indexY]
				text[indexY] = tempText[:indexX] + tempText[indexX+1:]

			elif event.key == 115 and toggleCtrl: #'s' key: Save the file
				with open("save.txt", 'w+') as f:
					for i in range(len(text) - 1):
						f.write(text[i] + '\n')
					f.write(text[len(text)-1])
					f.close()

			elif event.key == 273: #Up arrow key
				if indexY > 0: indexY -= 1
				if indexX > len(text[indexY]): indexX = len(text[indexY])

			elif event.key == 274: #Down arrow key 
				if indexY < len(text) - 1: indexY += 1
				if indexX > len(text[indexY]): indexX = len(text[indexY])

			elif event.key == 275: #Right arrow key
				if indexX < len(text[indexY]): indexX += 1
				elif indexY < len(text): 
					indexX = 0
					indexY += 1

			elif event.key == 276: #Left arrow key
				if indexX > 0: indexX -= 1
				elif indexY > 0:
					indexY -= 1
					indexX = len(text[indexY])

			elif event.key == 277: toggleInsert = not toggleInsert

			elif event.key == 278: indexX = 0 #Home Key

			elif event.key == 279: indexX = len(text[indexY]) #End Key

			elif event.key == 304 or event.key == 303: toggleShift = True #Shift key

			elif event.key == 306 or event.key == 305: toggleCtrl = True #Ctrl key

			elif event.key == 308 or event.key == 307: toggleAlt = True #Alt key

			else:
				if not toggleInsert:
					tempText = list(text[indexY])
					tempText.insert(indexX, event.unicode)
					text[indexY] = ''.join(tempText)
					indexX += 1
				else:
					tempText = list(text[indexY])
					tempText[indexX] = event.unicode
					text[indexY] = ''.join(tempText)
					indexX += 1

		elif event.type == pygame.KEYUP:
			if event.key == 304 or event.key == 303: toggleShift = False
			elif event.key == 306 or event.key == 305: toggleCtrl = False
			elif event.key == 308 or event.key == 307: toggleAlt = False
			# print(event.key)
	
	drawText()
			
pygame.quit()