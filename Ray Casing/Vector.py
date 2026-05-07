import pygame, numpy as np

class Vector2:
	def __init__(self, x=0, y=0):
		self.x = x
		self.y = y

	def translate(self, vect):
		return Vector2(self.x + vect.x, self.y + vect.y)

	def draw(self, win, color, endVect, thickness=1):
		pygame.draw.line(win, color, (self.x, self.y), (endVect.x, endVect.y), thickness)

	def normalize(self):
		self.x /= self.magnitude
		self.y /= self.magnitude

	def fromAngle(rads):
		return Vector2(np.cos(rads), np.sin(rads))

	def dist(vect1, vect2):
		return np.sqrt((vect1.x - vect2.x)**2 + (vect1.y - vect2.y)**2)

	@property
	def magnitude(self):
		return np.sqrt(self.x*self.x + self.y*self.y)

	def __mul__(self, other):
		return Vector2(self.x * other, self.y * other)

	__rmul__ = __mul__

	def __repr__(self):
		return f"Vector2({self.x}, {self.y})"

# a = Vector2(2, 4)
# a.normalize()
# print(a)