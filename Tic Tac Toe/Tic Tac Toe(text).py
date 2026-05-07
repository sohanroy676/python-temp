board = [" " for x in range(10)]

def printBoard(bod):
          print(bod[1]+"  | "+ bod[2]+" |  "+bod[3])
          print("-----------")
          print(bod[4]+"  | "+ bod[5]+" | "+bod[6])
          print("-----------")
          print(bod[7]+"  | "+ bod[8]+" | "+bod[9])

def isSpaceFree(bod,pos):
          if bod[pos] == " ": return True
          else: return False

def isWinner(bod, letter):
          if (bod[1] == bod[2] == bod[3] == letter) or (bod[4] == bod[5] == bod[6] == letter) or (bod[7] == bod[8] == bod[9] == letter) or (bod[1] == bod[4] == bod[7] == letter) or (bod[2] == bod[5] == bod[8] == letter) or (bod[3] == bod[6] == bod[9] == letter) or (bod[1] == bod[5] == bod[9] == letter) or (bod[3] == bod[5] == bod[7] == letter): return True

def insertLetter(bod, pos, letter):
          bod[pos] = letter

def isBoardFull(bod):
          if not " " in bod:
                    return True
          else:
                    return False

def playerMove(bod):
          run = True
          while run:
                    pos = input("Enter a pos to place an 'X' (1-9): ")
                    try:
                              pos = int(pos)
                              if pos>0 and pos<10:
                                        if isSpaceFree(bod, pos):
                                                  insertLetter(bod, pos, "X")
                                                  run = False
                                        else: print("Enter a position that is empty")
                              else: print("Enter a number between 0 and 10")

                    except: print("Enter a Valid Number")


def compMove(bod):
          bodCopy = bod[:]
          move = 0
          possibleSpaces = [x for x in range(0,len(bodCopy)) if bodCopy[x] == ' ' and x != 0]
          edges = []
          sides = []
          for i in possibleSpaces:
                    if i in [2,4,6,8]:
                              sides.append(i)
                              
          if len(sides) > 0:
                    i = selectRandom(sides)
                    move = sides[i]

          if 5 in possibleSpaces:
                    move = 5

          for i in possibleSpaces:
                    if i in [1,3,7,9]:
                              edges.append(i)
                              
          if len(edges) > 0:
                    i = selectRandom(edges)
                    move = edges[i]
                    
          for letter in ["O", "X"]:
                    for pos in possibleSpaces:
                              if isWinner(board, letter):
                                        move = pos                   
          return move
def selectRandom(li):
          import random
          num = random.randrange(0, len(li))
          return num

def main():
          while True:
                    if not isBoardFull(board):
                              if not isWinner(board, "O"):
                                        playerMove(board)
                                        printBoard(board)

                              else: 
                                        print("OH NOOOO, You LOst!!!")
                                        break

                              if not isWinner(board, "X"):
                                        move = compMove(board) 
                                        if move != 0:
                                                  insertLetter(board, move, 'O')
                                                  printBoard(board)
                                        else:
                                                  print("A Tie Game")
                                                  break
                              else: 
                                        print("Congrates!!! You Won")
                                        break

                    else:
                              print("A TIE GAME!!!")

main()
