SIDE: int = 75
BSIDE: int = 3*SIDE
WIDTH: int =  3*BSIDE
HEIGHT: int = 3*BSIDE
BORDERRAD: int = SIDE//3
FONTSIZE: int = int(SIDE*0.8)
XOFFSET: int = SIDE//5
BXOFFSET: int = XOFFSET*3
YOFFSET: int = SIDE//8
BYOFFSET: int = YOFFSET*3
LINEWIDTH: int = 10
BIGFONTSIZE: int = int(BSIDE*0.8)

SYMS = ["", "X", "O"]

SYMID: dict = {"X": 1, "O": 2}
PALETTE: dict = {"unselectedBG":(100, 100, 100), "selectedBG":(255, 255, 255), "transparent":(10,10,10), "BG":(0,0,0), "FG":(0,0,0)}

TYPEFACE: str = "freesansbold.ttf"