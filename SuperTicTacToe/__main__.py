from engine import *

WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Super Tic Tac Toe")

eng = SuperTTT()
eng.draw(WIN)

run: bool = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            eng.place(x//SIDE, y//SIDE, WIN)

pygame.quit()