import numpy as np

class Vector3:
	def __init__(self, *args):self.set(*args)

	def set(self, *args):
		if len(args) == 0:self.x, self.y, self.z = 0, 0, 0
		elif isinstance(args[0], Vector3):
			other = args[0]
			self.x = other.x
			self.y = other.y
			self.z = other.z
		elif len(args) == 1:
			self.x = args[0]
			self.y = 0
			self.z = 0
		elif len(args) == 2:
			self.x = args[0]
			self.y = args[1]
			self.z = 0
		else:
			self.x, self.y, self.z = args

	def magSq(self):return self.x**2 + self.y**2
	def mag(self):return np.sqrt(self.magSq())
	def copy(self):return Vector3(self.x, self.y, self.z)
	def dot(self, other):return self.x*other.x + self.y*other.y + self.z*other.z
	def normalize(self):
		v = self/self.mag()
		self.set(v)
		return self

	def __add__(self, other):return type(self)(self.x+other.x, self.y+other.y, self.z+other.z)

	def __sub__(self, other):return type(self)(self.x-other.x, self.y-other.y, self.z-other.z)

	def __mul__(self, other):return type(self)(self.x*other, self.y*other, self.z*other)

	def __div__(self, other):return type(self)(self.x/other, self.y/other, self.z/other)

	__radd__ = __add__
	__rsub__ = __sub__
	__rmul__ = __mul__
	__rdiv__ = __div__
	__truediv__ = __div__

	def __repr__(self):return f"({self.x}, {self.y}, {self.z})"

class Color(Vector3):
	def dec2hex(self):
		r = toHex(int(self.x*255))
		g = toHex(int(self.y*255))
		b = toHex(int(self.z*255))
		# print(r, g, b)
		return r+g+b

	def hex2dec(self, hx):
		self.x = toDec(hx[:2])/255
		self.y = toDec(hx[2:4])/255
		self.z = toDec(hx[4:6])/255

	def fromHex(hx):
		v = Color()
		v.hex2dec(hx)
		return v

class Image:
	def __init__(self, width, height):
		self.width = width
		self.height = height
		self.img = [[None for _ in range(width)] for _ in range(height)]

	def setPixel(self, x, y, color):self.img[y][x] = color

	# def writePPM(self, name):
	# 	with open(name+".ppm", 'w') as f:
	# 		f.write(self.encode())
	# 		f.close()

	# def encode(self):
	# 	encodedStr = ''
	# 	for index, row in enumerate(self.img):
	# 		for idx, col in enumerate(row):
	# 			encodedStr += col.dec2hex()
	# 			if idx < len(row)-1:encodedStr += ' '
	# 		if index < len(self.img)-1:encodedStr += '\n'
	# 	return encodedStr
	def writePPM(self, img_file):
		def to_byte(c):
			return round(max(min(c * 255, 255), 0))

		img_file.write("P3 {} {}\n255\n".format(self.width, self.height))
		for row in self.img:
			for color in row:
				img_file.write(
					"{} {} {} ".format(
						to_byte(color.x), to_byte(color.y), to_byte(color.z)
					)
				)
			img_file.write("\n")

	def __repr__(self):return str(self.img)

class Point(Vector3):pass

class Sphere:
	def __init__(self, center, radius, material):
		self.center = center
		self.radius = radius
		self.material = material

	def intersects(self, ray):
		sphereToRay = ray.origin - self.center
		b = 2 * ray.direction.dot(sphereToRay)
		c = sphereToRay.dot(sphereToRay) - (self.radius**2)

		d = b*b - 4*c

		if d >= 0:
			dist = (-b - np.sqrt(d))/2
			if dist > 0:return dist
		return None

class Ray:
	def __init__(self, origin, direction):
		self.origin = origin
		self.direction = direction.normalize()

class Scene:
	def __init__(self, camera, objects, width, height):
		self.camera = camera
		self.objects = objects
		self.width = width
		self.height = height

class RenderEngine:
	# def __init__(self, )
	def render(self, scene):
		width = scene.width
		height = scene.height
		x0 = -1.0
		x1 =  1.0
		xstep = (x1-x0)/(width-1)
		y1 = height/width
		y0 = y1*-1
		ystep = (y1-y0)/(height-1)

		camera = scene.camera
		img = Image(width, height)

		for i in range(height):
			y = y0 + i*ystep
			for j in range(width):
				x = x0 + j*xstep
				ray = Ray(camera, Point(x, y)-camera)
				img.setPixel(j, i, self.rayTrace(ray, scene))
		return img

	def rayTrace(self, ray, scene):
		color = Color(0,0,0)
		dist, obj = self.findNearest(ray, scene)
		if obj is None:return color
		pos = ray.origin + ray.direction * dist
		color += self.colorAt(obj, pos, scene)
		return color

	def findNearest(self, ray, scene):
		distMin = None
		objHit = None
		for obj in scene.objects:
			dist = obj.intersects(ray)
			if dist is not None and (objHit is None or dist < distMin):
				distMin = dist
				objHit = obj
		return distMin, objHit

	def colorAt(self, obj, pos, scene):
		return obj.material

def toHex(dec, minLen=-1):
	def format(num, minLen):
		if num > 9:num = ['A', 'B', 'C', 'D', 'E', 'F'][num-10]
		num = str(num)
		if len(num) < minLen:
			for i in range(minLen-len(num)):num = '0' + num
		return num

	q, r = dec//16, dec%16
	if q > 15:return toHex(q,minLen) + format(r,minLen)
	else:return format(q,minLen) + format(r,minLen)

def toDec(hx):
	def format(h):return {'0':0, '1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'A':10,'B':11,'C':12,'D':13,'E':14,'F':15}[h]
	num = 0
	for i in range(len(hx)):num += format(hx[i])*(16**(len(hx)-i-1))
	return num