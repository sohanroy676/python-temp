from Vector import *
import pygame

class Ray:
	def __init__(self, pos, rads):
		self.pos = pos
		self.dir = Vector2.fromAngle(rads)

	def show(self, win, color=(255, 255, 255, 200)):
		vect = self.pos.translate(self.dir * 10)
		self.pos.draw(win, color, vect, 10)

	def lookAt(self, x, y):
		self.dir.x = x - self.pos.x
		self.dir.y = y - self.pos.y
		self.dir.normalize()

	def rotate(self, degs):
		self.dir = Vector2.fromAngle(np.deg2rad(degs))

	def cast(self, wall):
		x1 = wall.a.x
		y1 = wall.a.y
		x2 = wall.b.x
		y2 = wall.b.y

		x3 = self.pos.x
		y3 = self.pos.y
		x4 = self.pos.x + self.dir.x
		y4 = self.pos.y + self.dir.y

		den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)

		if den == 0:return False

		t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
		u = -((x1 - x2) * (y1 - y3) - (y1 - y2) * (x1 - x3)) / den

		if t > 0 and t < 1 and u > 0:
			pt = Vector2()
			pt.x = x1 + t * (x2 - x1)
			pt.y = y1 + t * (y2 - y1)
			return pt
		return False
