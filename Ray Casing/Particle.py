from Ray import *
from Vector import *

class Particle:
	def __init__(self, x, y, angle):
		self.pos = Vector2(x, y)
		self.rays = np.array([])
		for i in range(-30, 30, 1):
			self.rays = np.append(self.rays, Ray(self.pos, np.deg2rad(i)))
		self.dir = Vector2.fromAngle(angle)

	def show(self, win, color=(255,255,255)):
		# pygame.draw.circle(win, color, (self.pos.x, self.pos.y), 3)
		for ray in self.rays:ray.show(win, color)

	def rotate(self, degs):
		for ray in self.rays:ray.rotate(degs)
		self.dir = Vector2.fromAngle(np.deg2rad(degs))

	def move(self, moveAmt):
		particle.pos.x += particle.dir.x * moveAmt[0]
		particle.pos.y += particle.dir.y * moveAmt[1]

	def look(self, win, walls, color=(255, 255, 255)):
		scene = np.array([])
		for ray in self.rays:
			record = float("inf")
			closest = None
			for wall in walls:
				pt = ray.cast(wall)
				if pt:
					d = Vector2.dist(self.pos, pt)
					if d < record:
						record = d
						closest = pt
			# if closest:
			# 	pygame.draw.line(win, color, (self.pos.x, self.pos.y), (closest.x, closest.y))
			scene = np.append(scene, record)
		return scene