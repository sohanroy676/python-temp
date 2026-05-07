from Vector import *
import pygame

class Boundry:
	def __init__(self, x1, y1, x2, y2):
		self.a = Vector2(x1, y1)
		self.b = Vector2(x2, y2)

	def show(self, win, color=(255, 255, 255)):
		self.a.draw(win, color, self.b)
