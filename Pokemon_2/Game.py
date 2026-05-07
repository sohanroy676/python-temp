import pygame, os

class Game:
    # settings = {"TILESIZE":32, "TILESINROW":20, "TILESINCOL":20, "TILESIZE2":16}
    settings = {"TILESIZE":16, "TILESINROW":60, "TILESINCOL":50}
    assets = {"tiles": {}, "objects":{}}
    def __init__(self):
        pygame.init()
        self.WINSIZE = [self.settings["TILESIZE"]*self.settings["TILESINROW"], self.settings["TILESIZE"]*self.settings["TILESINCOL"]]
        self.WIN = pygame.display.set_mode(self.WINSIZE)
        pygame.display.set_caption("Pokemon")

        self.running = True
        self.tile = pygame.image.load("D:\Programming\Python\Pokemon_2\\assets\Pokemon-Tileset 2.png")

        self.loadAssets()
        self.test()

    def test(self):
        y, i = 0, 0
        while (i < self.settings["TILESINCOL"]):
            j = 0
            x = 0
            y += 1
            while (j < self.settings["TILESINROW"]):
                x += 1
                self.WIN.blit(self.tile, pygame.Rect(j*self.settings["TILESIZE"], i*self.settings["TILESIZE"], self.settings["TILESIZE"], self.settings["TILESIZE"]), pygame.Rect(x, y, self.settings["TILESIZE"], self.settings["TILESIZE"]))
                x += self.settings["TILESIZE"]
                j += 1
            y += self.settings["TILESIZE"]
            i += 1

    def loadAssets(self):
        dir = "assets"
        for key in self.assets.keys():
            path = os.path.join(dir, key)
            for img in os.listdir(path):
                self.assets[key][img.split('.')[0]] = pygame.image.load(f"{path}\\{img}")

    def handleEvents(self):
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    self.running = False

                case pygame.KEYDOWN:
                    match event.key:
                        case pygame.K_ESCAPE:
                            self.running = False

    def update(self):
        pass

    def drawWin(self):
        # self.WIN.fill((0,0,0))

        # self.WIN.blit(self.assets["tiles"]["grass"], (0,0))

        pygame.display.update()

    def main(self):
        while self.running:
            self.handleEvents()
            self.update()
            self.drawWin()
        pygame.quit()