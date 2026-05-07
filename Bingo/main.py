import pygame, random, socket, threading
from pygame.locals import *
pygame.init()

WIDTH = 384
HEIGHT = 384
CAPTION = "Bingo"
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(CAPTION)

class Bingo:
	def __init__(self):
		self.board = [[0 for i in range(5)] for i in range(5)]
		self.score = 0

	def makeBoard(self):
		nums = [i for i in range(1, 26)]
		self.board = []
		for i in range(5):
			self.board.append([])
			for j in range(5):
				num = nums.pop(random.randrange(len(nums)))
				self.board[i].append(num)

	def index(self, num):
		index = None
		for i in range(5):
			for j in range(5):
				if self.board == num:index = [i, j]
		return index

	def clearBoard(self):
		self.board = [[0 for i in range(5)] for i in range(5)]

	def getScore(self):
		score = 0
		a = 0
		for i in range(5):
			for j in range(5):
				if self.board[i][j] == 0: a += 1
			if a == 5:score += 1
			a = 0
		
		for i in range(5):
			for j in range(5):
				if self.board[j][i] == 0: a += 1
			if a == 5:score += 1
			a = 0

		return score

def renderFont(text, size):
	font = pygame.font.Font("freesansbold.ttf", size)
	pytext = font.render(text, True, (255, 255, 255))
	pytexts_rect = pytext.get_rect()
	return pytext, pytexts_rect

pytext, pytext_rect = renderFont("Click on grid to place a number; (R)andom, (S)tart, (C)lear", 10)
pytext_rect.bottomleft = (0, HEIGHT)
WIN.blit(pytext, pytext_rect)

for i in range(0, 7):
	pygame.draw.line(WIN, (255, 255, 255), (i*64, 0), (i*64, HEIGHT-64))
	pygame.draw.line(WIN, (255, 255, 255), (0, i*64), (WIDTH-64, i*64))

bingo = Bingo()

placingNum = 1

started = False

HEADER = 4
PORT = 5050
FORMAT = "utf-8"
DISCONNECT = "!DISCONNECT"
SERVER = "192.168.1.7"
ADDR = (SERVER, PORT)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(ADDR)

def send(msg):
	message = msg.encode(FORMAT)
	msg_len = len(message)
	send_len = str(msg_len).encode(FORMAT)
	send_len += b' ' * (HEADER - len(send_len))
	client.send(send_len)
	client.send(message)

def recv():
	msg_len = client.recv(HEADER).decode(FORMAT)
	if msg_len:
		msg_len = int(msg_len)
		msg = client.recv(msg_len).decode(FORMAT)
	return msg

def handleMessages():
	global run
	connected = True
	while connected:
		msg = recv() 
		try:msg = int(msg)
		except:
			if msg == "LOSE":
				print("You Lost")
				run = False
				send(DISCONNECT)
		else:
			index = bingo.index(msg)
			bingo.board[index[0]][index[1]] = 0

thread = threading.Thread(target=handleMessages)
thread.start()

run = True
while run:#Main loop
	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:run = False
			elif not started:
				if event.key == K_r or event.key == K_c:
					for i in range(5):
						for j in range(5):
							pygame.draw.rect(WIN, (0,0,0), ((j*64)+10, (i*64)+10, 44, 44))
				if event.key == K_r:
					bingo.makeBoard()
					for i in range(5):
						for j in range(5):
							pytext, pytext_rect = renderFont(str(bingo.board[i][j]), 32)
							pytext_rect.x = (j*64)+10
							pytext_rect.y = (i*64)+15
							WIN.blit(pytext, pytext_rect)
				elif event.key == K_c:
					bingo.clearBoard()
				elif event.key == K_s:started = True

		elif event.type == MOUSEBUTTONDOWN:
			pos = pygame.mouse.get_pos()
			pos = [pos[0]//64, pos[1]//64]
			if not started:
				if pos[0] < 5 and pos[1] < 5 and bingo.board[pos[1]][pos[0]] == 0 and placingNum <= 25:
					bingo.board[pos[1]][pos[0]] = placingNum
					pytext, pytext_rect = renderFont(str(placingNum), 32)
					pytext_rect.x = (pos[0]*64)+10
					pytext_rect.y = (pos[1]*64)+15
					WIN.blit(pytext, pytext_rect)
					placingNum += 1
			else:
				if pos[0] < 5 and pos[1] < 5 and bingo.board[pos[1]][pos[0]] != 0:
					num = bingo.board[pos[1]][pos[0]]
					bingo.board[pos[1]][pos[0]] = 0
					send(str(num))

	pygame.draw.rect(WIN, (0,0,0), (WIDTH-55, HEIGHT-55, 64, HEIGHT))

	for i in range(5):
		if i >= bingo.score:
			pytext, pytext_rect = renderFont("BINGO"[i], 64)
			pytext_rect.x = WIDTH-60
			pytext_rect.y = (i*64)+10
			WIN.blit(pytext, pytext_rect)

	if bingo.score == 5:
		send("WIN")
		send(DISCONNECT)
		run = False
		print("You WIN")

	pygame.display.update()


pygame.quit()