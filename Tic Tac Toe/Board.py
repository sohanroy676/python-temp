import random
class Board:
    playerTurn = True
    continueGame = True
    compSymbol = ''
    playerSymbol = ''
    def __init__(self, compSymbol='O', playerSymbol='X'):
        self.makeBoard()
        self.compSymbol, self.playerSymbol = compSymbol, playerSymbol
    
    def isWinner(self, symbol): #Checking for winners
        b = self.board[:]
        if ((b[1] == b[2] == b[3] == symbol) or (b[4] == b[5] == b[6] == symbol) or (b[7] == b[8] == b[9] == symbol) or (b[1] == b[4] == b[7] == symbol) or \
            (b[2] == b[5] == b[8] == symbol) or (b[3] == b[6] == b[9] == symbol) or (b[3] == b[5] == b[7] == symbol) or (b[1] == b[5] == b[9] == symbol)):
            return True
        else: return False
    
    def compMove(self): #Computer Move
        possibleSpaces = [x for x in range(1,len(self.board)) if self.board[x] == '']
        edges = [i for i in [1,3,7,9] if i in possibleSpaces]
        sides = [i for i in [2,4,6,8] if i in possibleSpaces]
        for symbl in [self.compSymbol, self.playerSymbol]: #Checking if there is a winning move
            for i in possibleSpaces:
                self.board[i] = symbl
                if self.isWinner(symbl):return i
                self.board[i] = ''
        if len(edges) > 0: return random.choice(edges) #if no winning move then get a random empty edge
        if len(sides) > 0: return random.choice(sides) #if no empty edge then get a random empty edge
        if 5 in possibleSpaces: return 5 #if nothing else is empty
    
    def makeBoard(self): #creates a new board
        self.board = ['' for i in range(10)]
        self.board[0] = ' '
    
    def isBoardFull(self): #Checking if the board is full
        return '' not in self.board
    
    def gameMoves(self): #The GAME MOVES
        if self.continueGame:
            if not self.isBoardFull():
                if self.isWinner(self.compSymbol): 
                    print("OH NOOOO, You LOst!!!")
                    self.continueGame = False
                if not self.playerTurn:
                    if not self.isWinner(self.playerSymbol):
                        move = self.compMove()
                        if move: 
                            self.board[move] = self.compMove
                            self.playerTurn = True
                        else:
                            print("A Tie Game")
                            self.continueGame = False
                    else: 
                        print("Congrates!!! You Won")
                        self.continueGame = False
            else: 
                print("A TIE GAME!!!")
                self.continueGame = False
    
    def placePlayer(self, index):
        if not self.board[index]: 
            self.board[index] = self.playerSymbol
            self.playerTurn = False
