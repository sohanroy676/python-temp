from classes import PAWN, ROOK, KNIGHT, BISHOP, QUEEN, KING, Piece, in_2Dlist
import pygame
from pygame.locals import *
pygame.init()

WIN_SIZE = (512, 512)
WIN = pygame.display.set_mode(WIN_SIZE)
pygame.display.set_caption("Chess")
clock = pygame.time.Clock()

#PAWN, ROOK, KNIGHT, Bishop, QUEEN, KING
#1 7   2 8    3 9     4 10    5 11   6 12
board = [[25,27,29,31,32,30,28,26],
		 [17,18,19,20,21,22,23,24],
		 [0,0,0,0,0,0,0,0],
		 [0,0,0,0,0,0,0,0],
		 [0,0,0,0,0,0,0,0],
		 [0,0,0,0,0,0,0,0],
		 [1,2,3,4,5,6,7,8],
		 [9,11,13,15,16,14,12,10]]

cell_size = 64

images = []
for i in range(8):images.append(pygame.image.load("W_PAWN.png").convert())
for i in range(2):images.append(pygame.image.load("W_Rook.png").convert())
for i in range(2):images.append(pygame.image.load("W_Knight.png").convert())
for i in range(2):images.append(pygame.image.load("W_Bishop.png").convert())
images.append(pygame.image.load("W_Queen.png").convert())
images.append(pygame.image.load("W_King.png").convert())
for i in range(8):images.append(pygame.image.load("B_PAWN.png").convert())
for i in range(2):images.append(pygame.image.load("B_Rook.png").convert())
for i in range(2):images.append(pygame.image.load("B_Knight.png").convert())
for i in range(2):images.append(pygame.image.load("B_Bishop.png").convert())
images.append(pygame.image.load("B_Queen.png").convert())
images.append(pygame.image.load("B_King.png").convert())
for i in images:i.set_colorkey((181,230,29))

movable_sqs = {"Empty":[], "Killable":[]}

pawn_w1 = PAWN("WHITE", (0,6))
pawn_w2 = PAWN("WHITE", (1,6))
pawn_w3 = PAWN("WHITE", (2,6))
pawn_w4 = PAWN("WHITE", (3,6))
pawn_w5 = PAWN("WHITE", (4,6))
pawn_w6 = PAWN("WHITE", (5,6))
pawn_w7 = PAWN("WHITE", (6,6))
pawn_w8 = PAWN("WHITE", (7,6))
rook_w1 = ROOK("WHITE", (0,7))
rook_w2 = ROOK("WHITE", (7,7))
knight_w1 = KNIGHT("WHITE", (1,7))
knight_w2 = KNIGHT("WHITE", (6,7))
bishop_w1 = BISHOP("WHITE", (2,7))
bishop_w2 = BISHOP("WHITE", (5,7))
queen_w = QUEEN("WHITE", (3,7))
king_w = KING("WHITE", (4,7))

pawn_b1 = PAWN("BLACK", (0,1))
pawn_b2 = PAWN("BLACK", (1,1))
pawn_b3 = PAWN("BLACK", (2,1))
pawn_b4 = PAWN("BLACK", (3,1))
pawn_b5 = PAWN("BLACK", (4,1))
pawn_b6 = PAWN("BLACK", (5,1))
pawn_b7 = PAWN("BLACK", (6,1))
pawn_b8 = PAWN("BLACK", (7,1))
rook_b1 = ROOK("BLACK", (0,0))
rook_b2 = ROOK("BLACK", (7,0))
knight_b1 = KNIGHT("BLACK", (1,0))
knight_b2 = KNIGHT("BLACK", (6,0))
bishop_b1 = BISHOP("BLACK", (2,0))
bishop_b2 = BISHOP("BLACK", (5,0))
queen_b = QUEEN("BLACK", (3,0))
king_b = KING("BLACK", (4,0))

def draw_board():
	color = [(255,255,255), (119,149,86)]
	i = 0
	for y in range(len(board)):
		for x in range(len(board[y])):
			pygame.draw.rect(WIN, color[i%2], (x*cell_size, y*cell_size, cell_size, cell_size))
			for j in movable_sqs["Empty"]:pygame.draw.rect(WIN, (0,0,255), (j[0]*cell_size, j[1]*cell_size, cell_size, cell_size))
			for j in movable_sqs["Killable"]:pygame.draw.rect(WIN, (255,0,0), (j[0]*cell_size, j[1]*cell_size, cell_size, cell_size))
			if board[y][x] > 0:WIN.blit(pygame.transform.scale(images[board[y][x]-1], (35,45)), (x*cell_size+15, y*cell_size+9))
			i += 1
		i += 1
		
Piece.board = board
instance = None
current_color = "WHITE"

run = True
while run:
	for event in pygame.event.get():
		if event.type == QUIT:run = False
		elif event.type == KEYDOWN:
			if event.key == K_ESCAPE:run = False
		elif event.type == MOUSEBUTTONDOWN:
			x, y = pygame.mouse.get_pos()
			x, y = x//cell_size, y//cell_size
			if board[y][x] != 0 and (x,y) not in movable_sqs["Empty"] and (x,y) not in movable_sqs["Killable"]:
				instance = Piece.instances[board[y][x]-1]
				empty, kill = [], []
				if instance.color == current_color:
					for i in instance.get_movable_sqs():
						if board[i[1]][i[0]] == 0:empty.append(i)
						else:kill.append(i)
				movable_sqs["Empty"], movable_sqs["Killable"] = empty[:], kill[:]
				if instance.piece_type == "KING":
					# opp_instance = instance.get_checked()
					# for i in opp_instance:
					# 	print(i.piece_type)
					# 	print(i.get_movable_sqs())
					print(instance.get_checked_sqs())
			else:
				if instance and (x,y) in movable_sqs["Empty"] or (x,y) in movable_sqs["Killable"]:
					instance.move((x,y))
					if instance.piece_type == "PAWN":instance.double_move = False
					current_color = "BLACK" if current_color == "WHITE" else "WHITE"
				movable_sqs = {"Empty":[], "Killable":[]}
				instance = None
				# print(movable_sqs)

	clock.tick(60)
	
	draw_board()

	pygame.display.update()

pygame.quit()
