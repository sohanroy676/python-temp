from consts import *
import pygame
pygame.init()

FONT = pygame.font.Font(TYPEFACE, FONTSIZE)
BIGFONT = pygame.font.Font(TYPEFACE, BIGFONTSIZE)
SYMTXT: list = [FONT.render('', True, PALETTE["FG"]), FONT.render('X', True, PALETTE["FG"]), FONT.render('O', True, PALETTE["FG"]), BIGFONT.render('X', True, PALETTE["FG"]), BIGFONT.render('O', True, PALETTE["FG"])]

def isWin(b, s) -> bool:
    return (b[0] == b[1] == b[2] == s or b[3] == b[4] == b[5] == s or b[6] == b[7] == b[8] == s or \
            b[0] == b[3] == b[6] == s or b[1] == b[4] == b[7] == s or b[2] == b[5] == b[8] == s or \
            b[0] == b[4] == b[8] == s or b[2] == b[4] == b[6] == s)
class TTT:
    def __init__(self) -> None:
        self.board : list[int] = [[0 for i in range(3)] for j in range(3)]
        self.status = 0
        self.makeSurf()

    def makeSurf(self) -> None:
        self.surf = pygame.Surface((BSIDE, BSIDE))
        self.surf.fill(PALETTE["transparent"])
        self.surf.set_colorkey(PALETTE["transparent"])
        self.draw()

    def place(self, i: int, j: int, sym: int) -> bool:
        if (self.board[i][j]): return True
        self.board[i][j] = sym

        self.update(sym)
        self.draw()
    
    def isWin(self, s: int) -> bool:
        # b = self.board
        # if (set(b[0]) == {s} or set(b[1]) == {s} or set(b[2]) == {s} or \
        #     b[0][0] == b[1][0] == b[2][0] == s or b[0][1] == b[1][1] == b[2][1] == s or b[0][2] == b[1][2] == b[2][2] == s or \
        #     b[0][0] == b[1][1] == b[2][2] == s or b[0][2] == b[1][1] == b[0][2] == s):
        #     return True
        return isWin([j for i in self.board for j in i], s)
        
    def isDraw(self) -> bool:
        return not (True in [True if 0 in i else False for i in self.board])

    def update(self, s: int) -> None:
        o: int = s%2 + 1
        if (self.isWin(s)): self.status = s
        elif (self.isWin(o)): self.status = o
        elif (self.isDraw()): self.status = self.getMax()

    def getMax(self) -> int:
        xCount = 0
        for i in self.board:
            for j in i:
                if j == SYMID["X"]: xCount += 1
        
        return SYMID["X"] if xCount > 4 else SYMID["O"]

    def draw(self) -> None:
        if (self.status):
            self.surf.fill(PALETTE["transparent"])
            self.surf.blit(SYMTXT[self.status+2], (BXOFFSET, BYOFFSET))
            return
        
        for i in range(3):
            pygame.draw.line(self.surf, PALETTE["FG"], (0, i*SIDE), (BSIDE, i*SIDE))
            pygame.draw.line(self.surf, PALETTE["FG"], (i*SIDE, 0), (i*SIDE, BSIDE))
        
        for i, row in enumerate(self.board):
            for j, s in enumerate(row):
                self.surf.blit(SYMTXT[s], (j*SIDE + XOFFSET, i*SIDE + YOFFSET))

class SuperTTT:
    def __init__(self) -> None:
        self.board = [[TTT() for i in range(3)] for j in range(3)]
        self.selectedIdx = -1
        self.selectedSym = 1
        self.makeSurf()

    def makeSurf(self) -> None:
        self.surf = pygame.Surface((WIDTH, HEIGHT))
        self.surf.fill(PALETTE["BG"])
    
    def draw(self, WIN: pygame.Surface) -> None:
        for i, row in enumerate(self.board):
            for j, t in enumerate(row):
                pygame.draw.rect(self.surf, PALETTE["selectedBG"] if (i*3 + j == self.selectedIdx) else PALETTE["unselectedBG"], (j*BSIDE, i*BSIDE, BSIDE, BSIDE), border_radius=BORDERRAD)
                self.surf.blit(t.surf, (j*BSIDE, i*BSIDE))
        
        for i in range(3):
            pygame.draw.line(self.surf, PALETTE["FG"], (0, i*BSIDE), (WIDTH, i*BSIDE), LINEWIDTH)
            pygame.draw.line(self.surf, PALETTE["FG"], (i*BSIDE, 0), (i*BSIDE, HEIGHT), LINEWIDTH)

        WIN.blit(self.surf, (0, 0))
        pygame.display.update()
    
    def place(self, j: int, i: int, WIN: pygame.Surface) -> None:
        bi, bj = i//3, j//3
        i, j = i%3, j%3
        if (self.selectedIdx < 0) or (bi*3 + bj == self.selectedIdx):
            if self.board[bi][bj].place(i, j, self.selectedSym): return

            self.selectedSym = 1 + self.selectedSym%2

            self.selectedIdx = i*3 + j
            if self.getByIdx(self.selectedIdx).status: self.selectedIdx = -1

            self.draw(WIN)

            if (self.update()): self.reset()
    
    def getByIdx(self, idx: int) -> TTT: return self.board[idx//3][idx%3]
    
    def update(self) -> bool:
        o = self.selectedSym
        s = o%2 + 1
        b = [j.status for i in self.board for j in i]
        if isWin(b, s): print(f"{SYMS[s]} Won")
        elif isWin(b, o): print(f"{SYMS[o]} Won")
        elif 0 not in b:
            xCount = 0
            for i in b: 
                if i == SYMID["X"]: xCount += 1
            if xCount > 4: print("X won")
            else: print("O won")
        else: return False

        return True
    
    def reset(self) -> None:
        pygame.quit()
        exit()