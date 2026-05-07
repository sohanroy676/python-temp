import pygame
pygame.init()

def in_2Dlist(element, list_):
	if isinstance(element, tuple) or isinstance(element, list):
		if element[1] >= 0 and element[1] < len(list_) and element[0] >= 0 and element[0] < len(list_[element[1]]):return True
	else:
		for i in list_:
			if element in i:return True
	return False

class Piece:
	board = []
	colors = {"WHITE":0, "BLACK":1}
	types = ["PAWN", "ROOK", "KNIGHT", "BISHOP", "QUEEN", "KING"]
	instances = []
	def __init__(self, piece_type, color, pos):
		self.piece_type = piece_type.upper()
		self.color = color.upper()
		self.pos = [pos[0], pos[1]]
		if not self.piece_type in Piece.types and self.color in Piece.colors and in_2Dlist(self.pos, Piece.board):
			raise ValueError
		self.opposite_color = "BLACK" if self.color == "WHITE" else "WHITE"
		Piece.instances.append(self)
		self.value = len(Piece.instances)
		self.dir_ = -1 if self.color == "WHITE" else 1

	def move(self, pos):
		Piece.board[self.pos[1]][self.pos[0]] = 0
		self.pos = pos
		Piece.board[self.pos[1]][self.pos[0]] = self.value
		if self.piece_type == "PAWN" and ((self.color == "WHITE" and self.pos[1] == 0) or (self.color == "BLACK" and self.pos[1] == 1)):
			i = 0
			for j in Piece.instances:
				if j.piece_type == "QUEEN" and self.color == j.color:break
				i += 1
			Piece.board[self.pos[1]][self.pos[0]] = Piece.instances[i-1].value

Piece.board = [11]
class PAWN(Piece):
	def __init__(self, color, pos):
		super().__init__("PAWN", color, pos)
		self.double_move = True

	def get_movable_sqs(self):
		movable_sqs = []
		if in_2Dlist((self.pos[0], self.pos[1]+self.dir_), Piece.board) and Piece.board[self.pos[1]+self.dir_][self.pos[0]] == 0:
			movable_sqs.append((self.pos[0], self.pos[1]+self.dir_))
			if self.double_move and in_2Dlist((self.pos[0], self.pos[1]+(self.dir_*2)), Piece.board) and Piece.board[self.pos[1]+(self.dir_*2)][self.pos[0]] == 0:
				movable_sqs.append((self.pos[0], self.pos[1]+(self.dir_*2)))
				# self.double_move = False
		if in_2Dlist((self.pos[0]-1, self.pos[1]+self.dir_), Piece.board):
			if (Piece.board[self.pos[1]+self.dir_][self.pos[0]-1] != 0 and Piece.instances[Piece.board[self.pos[1]+self.dir_][self.pos[0]-1]-1].color == self.opposite_color):
				movable_sqs.append((self.pos[0]-1, self.pos[1]+self.dir_))
		if in_2Dlist((self.pos[0]+1, self.pos[1]+self.dir_), Piece.board):
			if (Piece.board[self.pos[1]+self.dir_][self.pos[0]+1] != 0 and Piece.instances[Piece.board[self.pos[1]+self.dir_][self.pos[0]+1]-1].color == self.opposite_color):
				movable_sqs.append((self.pos[0]+1, self.pos[1]+self.dir_))
		return movable_sqs

class ROOK(Piece):
	def __init__(self, color, pos):
		super().__init__("ROOK", color, pos)

	def get_movable_sqs(self):
		movable_sqs = []
		for i in range(self.pos[1]-1, -1, -1): #-y
			if Piece.board[i][self.pos[0]] == 0:movable_sqs.append((self.pos[0], i))
			elif Piece.instances[Piece.board[i][self.pos[0]]-1].color == self.opposite_color:
				movable_sqs.append((self.pos[0], i))
				break
			else: break
		for i in range(self.pos[1]+1, len(Piece.board)): #+y
			if Piece.board[i][self.pos[0]] == 0:movable_sqs.append((self.pos[0], i))
			elif Piece.instances[Piece.board[i][self.pos[0]]-1].color == self.opposite_color:
				movable_sqs.append((self.pos[0], i))
				break
			else: break
		for i in range(self.pos[0]-1, -1, -1): #-x
			if Piece.board[self.pos[1]][i] == 0:movable_sqs.append((i, self.pos[1]))
			elif Piece.instances[Piece.board[self.pos[1]][i]-1].color == self.opposite_color:
				movable_sqs.append((i, self.pos[1]))
				break
			else: break
		for i in range(self.pos[0]+1, len(Piece.board[0])): #+x
			if Piece.board[self.pos[1]][i] == 0:movable_sqs.append((i, self.pos[1]))
			elif Piece.instances[Piece.board[self.pos[1]][i]-1].color == self.opposite_color:
				movable_sqs.append((i, self.pos[1]))
				break
			else: break
		return movable_sqs


class KNIGHT(Piece):
	def __init__(self, color, pos):
		super().__init__("KNIGHT", color, pos)

	def get_movable_sqs(self):
		movable_sqs = []
		for i in [1, -1]:
			for j in [1, -1]:
				x, y = self.pos[0]+i, self.pos[1]+(2*j)
				if in_2Dlist((x,y), Piece.board) and (Piece.board[y][x] == 0 or Piece.instances[Piece.board[y][x]-1].color == self.opposite_color):
					movable_sqs.append((x,y))
				x, y = self.pos[0]+(2*j), self.pos[1]+i
				if in_2Dlist((x,y), Piece.board) and (Piece.board[y][x] == 0 or Piece.instances[Piece.board[y][x]-1].color == self.opposite_color):
					movable_sqs.append((x,y))
		return movable_sqs


class BISHOP(Piece):
	def __init__(self, color, pos):
		super().__init__("BISHOP", color, pos)

	def get_movable_sqs(self):
		movable_sqs = []
		x, y = self.pos[0]-1, self.pos[1]-1
		while in_2Dlist((x,y), Piece.board):# -x, -y
			if Piece.board[y][x] == 0: movable_sqs.append((x,y))
			elif Piece.instances[Piece.board[y][x]-1].color == self.opposite_color:
				movable_sqs.append((x,y))
				break
			else:break
			x, y = x-1, y-1

		x, y = self.pos[0]-1, self.pos[1]+1
		while in_2Dlist((x,y), Piece.board):# -x, +y
			if Piece.board[y][x] == 0: movable_sqs.append((x,y))
			elif Piece.instances[Piece.board[y][x]-1].color == self.opposite_color:
				movable_sqs.append((x,y))
				break
			else: break
			x, y = x-1, y+1

		x, y = self.pos[0]+1, self.pos[1]-1
		while in_2Dlist((x,y), Piece.board):# +x, -y
			if Piece.board[y][x] == 0: movable_sqs.append((x,y))
			elif Piece.instances[Piece.board[y][x]-1].color == self.opposite_color:
				movable_sqs.append((x,y))
				break
			else: break
			x, y = x+1, y-1
		
		x, y = self.pos[0]+1, self.pos[1]+1
		while in_2Dlist((x,y), Piece.board):# +x, +y
			if Piece.board[y][x] == 0: movable_sqs.append((x,y))
			elif Piece.instances[Piece.board[y][x]-1].color == self.opposite_color:
				movable_sqs.append((x,y))
				break
			else: break
			x, y = x+1, y+1

		return movable_sqs

class QUEEN(Piece):
	def __init__(self, color, pos):
		super().__init__("QUEEN", color, pos)

	def get_movable_sqs(self):
		movable_sqs = []
		rookSqs = ROOK(self.color, self.pos).get_movable_sqs()
		bishopSqs = BISHOP(self.color, self.pos).get_movable_sqs()
		for i in rookSqs: movable_sqs.append(i)
		for i in bishopSqs: movable_sqs.append(i)
		return movable_sqs

class KING(Piece):
	def __init__(self, color, pos):
		super().__init__("KING", color, pos)
		self.checkmated = False

	def get_movable_sqs(self):
		movable_sqs = []
		# (+x, +y), (+x, -y), (-x, +y), (-x, -y)
		for i in [1,-1]:
			for j in [1,-1]:
				x, y = self.pos[0]+i, self.pos[1]+j
				# self.pos[0] += i
				# print(self.checked())
				if self.get_checked_sqs((x,y)):
					if in_2Dlist((x,y), Piece.board) and (Piece.board[y][x] == 0 or Piece.instances[Piece.board[y][x]-1].color == self.opposite_color):
						movable_sqs.append((x,y))
				# self.pos[0] -= i
		# (+x, y), (-x, y), (x, +y), (x, -y)
		for i in [1, -1]:
			x, y = self.pos[0]+i, self.pos[1]+i
			# self.pos[1] += i
			if self.get_checked_sqs((x,y)):
				if in_2Dlist((x,y-i), Piece.board) and (Piece.board[self.pos[1]][x] == 0 or Piece.instances[Piece.board[self.pos[1]][x]-1].color == self.opposite_color):
					movable_sqs.append((x, self.pos[1]))
				if in_2Dlist((x-i,y), Piece.board) and (Piece.board[y][self.pos[0]] == 0 or Piece.instances[Piece.board[y][self.pos[0]]-1].color == self.opposite_color):
					movable_sqs.append((self.pos[0], y))
			# self.pos[1] -= i
		if not movable_sqs:self.checkmated = True
		return movable_sqs

	def get_opposite_moves(self, pos=None):
		if pos != None:pos = [self.pos[0], self.pos[1]]
		j = []
		for i in Piece.instances:
			if i.color == self.opposite_color:
				# print(i.get_movable_sqs())
				# if pos in i.get_movable_sqs():return True
				j.append(i)
		return j

	def get_checked_sqs(self, pos=None):
		if pos != None:pos = [self.pos[0], self.pos[1]]
		opposite_moves = self.get_opposite_moves(pos)
		sqs = []
		for i in opposite_moves:
			print(i.get_movable_sqs())
			if pos in i.get_movable_sqs():sqs.append((pos))
		return sqs