import pygame, os

ROOT = "D:\\Programming\\Python\\Pokemon_2\\"

class Game:
    # settings = {"TILESIZE":32, "TILESINROW":20, "TILESINCOL":20, "TILESIZE2":16}
    settings = {"TILESIZE":16, "TILESINROW":70, "TILESINCOL":47}
    assets = {"tiles": {}, "objects":{}}
    def __init__(self):
        pygame.init()
        self.WINSIZE = [self.settings["TILESIZE"]*self.settings["TILESINROW"], self.settings["TILESIZE"]*self.settings["TILESINCOL"]]
        self.WIN = pygame.display.set_mode(self.WINSIZE)
        pygame.display.set_caption("Pokemon")

        self.running = True
        self.place = False

        self.selectedTiles = [pygame.Rect(0, 0, 0, 0), 0]
        self.placePos = pygame.Rect(0,0,0,0)
        self.tilesPalletWidth = 28*self.settings["TILESIZE"]
        self.map = pygame.Surface((self.WINSIZE[0] - self.tilesPalletWidth, self.WINSIZE[1]))

        self.mapDims = [self.settings["TILESINROW"]*self.settings["TILESIZE"], self.settings["TILESINCOL"]*self.settings["TILESIZE"], 0, 0]

        self.font = pygame.font.Font("freesansbold.ttf", 32)

        self.saving = False
        self.mapName = ""

        self.loadAssets()

    def getTilesPallet(self):
        self.tilesPallet = pygame.Surface((self.tilesPalletWidth, self.WINSIZE[1]))
        self.tilesPallet.fill((255,255,255))
        y, i = 0, 0
        while (i < self.settings["TILESINCOL"]):
            j = 0
            x = 0
            y += 1
            while (j < self.settings["TILESINROW"]):
                x += 1
                self.tilesPallet.blit(self.tileSheet, pygame.Rect(j*self.settings["TILESIZE"], i*self.settings["TILESIZE"], self.settings["TILESIZE"], self.settings["TILESIZE"]), pygame.Rect(x, y, self.settings["TILESIZE"], self.settings["TILESIZE"]))
                x += self.settings["TILESIZE"]
                j += 1
            y += self.settings["TILESIZE"]
            i += 1

    def loadAssets(self):
        self.tileSheet = pygame.image.load(f"{ROOT}assets\\tiles\\tilesheet.png")
        self.tileSheet.set_colorkey((255,255,255))
        self.tilesPallet = pygame.Surface((28*self.settings["TILESIZE"], self.WINSIZE[1]))
        self.tilesPallet.fill((255,255,255))
        self.tilesPallet.blit(self.tileSheet, (0, 0))
        # dir = "assets"
        # for key in self.assets.keys():
        #     path = os.path.join(dir, key)
        #     for img in os.listdir(path):
        #         self.assets[key][img.split('.')[0]] = pygame.image.load(f"{path}\\{img}")

    def handleEvents(self):
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    self.running = False

                case pygame.KEYDOWN:
                    match (event.key, self.saving):
                        case (pygame.K_ESCAPE, True | False):
                            self.running = False
                        case (pygame.K_e, False):
                            self.selectedTiles[0].width = self.selectedTiles[0].height = self.settings["TILESIZE"]
                            self.selectedTiles[1] = pygame.Surface((self.selectedTiles[0].width, self.selectedTiles[0].height))
                            self.selectedTiles[1].fill((0,0,0, 100))
                        case (pygame.K_c, False):
                            self.map.fill((0,0,0))
                        case (pygame.K_s, False):
                            self.saving = True
                        case (pygame.K_RETURN, True):
                            w = self.mapDims[2] - self.mapDims[0]
                            h = self.mapDims[3] - self.mapDims[1]
                            map = pygame.Surface((w, h))
                            print(self.mapDims, w, h)
                            map.blit(self.map, (0, 0), pygame.Rect(self.mapDims[0], self.mapDims[1], w, h))
                            pygame.image.save(map, os.path.join(ROOT, "assets", "maps", self.mapName+".png"))
                            self.saving = False
                        case (pygame.K_BACKSPACE, True):
                            self.mapName = self.mapName[:-1]
                        case (_, True):
                            self.mapName += event.unicode
                
                case pygame.MOUSEBUTTONDOWN:
                    match (event.button, self.mousePos[0] < self.tilesPalletWidth):
                        case (1, True):
                            self.selectedTiles[0].x = (self.mousePos[0]//self.settings["TILESIZE"]) * self.settings["TILESIZE"]
                            self.selectedTiles[0].y = (self.mousePos[1]//self.settings["TILESIZE"]) * self.settings["TILESIZE"]
                        case (1, False):
                            if (self.selectedTiles[1]): self.place = True
                            x = (self.mousePos[0]//self.settings["TILESIZE"]) * self.settings["TILESIZE"]
                            y = (self.mousePos[1]//self.settings["TILESIZE"]) * self.settings["TILESIZE"]
                            if x - self.tilesPalletWidth < self.mapDims[0]: self.mapDims[0] = x - self.tilesPalletWidth
                            if x - self.tilesPalletWidth + self.selectedTiles[0].width > self.mapDims[2]: self.mapDims[2] = x - self.tilesPalletWidth + self.selectedTiles[0].width
                            if y < self.mapDims[1]: self.mapDims[1] = y
                            if y + self.selectedTiles[0].width > self.mapDims[3]: self.mapDims[3] = y + self.selectedTiles[0].width
                            print(self.mapDims)
                        case _:
                            self.selectedTiles[1] = 0

                case pygame.MOUSEBUTTONUP:
                    match (event.button, self.mousePos[0] < self.tilesPalletWidth, self.place):
                        case (1, True, False):
                            self.selectedTiles[0].width = ((self.mousePos[0] - self.selectedTiles[0].x) // self.settings["TILESIZE"] + 1) * self.settings["TILESIZE"]
                            self.selectedTiles[0].height = ((self.mousePos[1] - self.selectedTiles[0].y) // self.settings["TILESIZE"] + 1) * self.settings["TILESIZE"]
                            if self.selectedTiles[0].x + self.selectedTiles[0].width - self.tilesPalletWidth > self.mapDims[2]: self.mapDims[2] = self.selectedTiles[0].x + self.selectedTiles[0].width - self.tilesPalletWidth
                            if self.selectedTiles[0].y + self.selectedTiles[0].height > self.mapDims[3]: self.mapDims[3] = self.selectedTiles[0].y + self.selectedTiles[0].height
                            self.selectedTiles[1] = pygame.Surface((self.selectedTiles[0].width, self.selectedTiles[0].height))
                            self.selectedTiles[1].blit(self.tileSheet, (0, 0), self.selectedTiles[0])
                            self.selectedTiles[1].set_colorkey((0,0,0))
                            self.selectedTiles[1].set_alpha(100)

                        case (1, False, True | False):
                            self.place = False
                        case _:
                            self.selectedTiles[1] = 0
    def update(self):
        pass

    def drawWin(self):
        self.WIN.blit(self.tilesPallet, (0, 0))
        self.WIN.blit(self.map, (self.tilesPallet.get_rect().right, 0))
        if self.selectedTiles[1]:
            pygame.draw.rect(self.WIN, (255, 0, 0), self.selectedTiles[0], 2)
        
        if self.mousePos[0] > self.tilesPalletWidth and self.selectedTiles[1]:
            self.placePos.x = (self.mousePos[0]//self.settings["TILESIZE"])*self.settings["TILESIZE"]
            self.placePos.y = (self.mousePos[1]//self.settings["TILESIZE"])*self.settings["TILESIZE"]
            if (self.place): self.map.blit(self.selectedTiles[1], (self.placePos.x - self.tilesPalletWidth, self.placePos.y))
            self.WIN.blit(self.selectedTiles[1], self.placePos)

        if self.saving:
            self.WIN.blit(self.font.render(f"MapName:{self.mapName}", True, (0, 0, 0), (255, 255, 255)), (self.tilesPalletWidth, 50))

        pygame.display.update()

    def main(self):
        while self.running:
            self.mousePos = pygame.mouse.get_pos()
            self.handleEvents()
            self.update()
            self.drawWin()
        pygame.quit()