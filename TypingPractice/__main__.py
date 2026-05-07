import pygame, random
pygame.init()

WIDTH = 500
HEIGHT = 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Typing Practice")

selectingChars = True
selectedChars = set()
defaultChars = {'f', 'd', 's', 'a', 'j', 'k,', 'l', ';', ' '}
lineNum = 0
col = 0

def handleKey(key):
    checkLetter(key)

def checkLetter(letter):
    pass

run = True
while run:
    for event in pygame.event.get():
        match event.type:
            case pygame.QUIT: run = False

            case pygame.KEYDOWN:
                match selectingChars:
                    case True:
                        match event.key:
                            case pygame.K_RETURN:
                                if len(selectedChars) == 0: selectedChars = set(defaultChars)
                                selectingChars = False
                    
                            case pygame.K_SPACE: selectedChars.add(' ')
                    
                            case _: selectedChars.add(event.unicode)
                        
                    case False:
                        match event.key:
                            case pygame.K_RETURN:
                                lineNum += 1
                                col = 0
                            case pygame.K_SPACE:
                                handleKey(' ')
                            
                            case _:
                                handleKey(event.unicode)

pygame.quit()