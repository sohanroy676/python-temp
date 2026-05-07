class Vector:
	def __init__(self, *v):self.v = list(v)

	@classmethod
	def fromlist(cls, v):
		if not isinstance(v, list):
			raise TypeError
		inst = cls()
		inst.v = v
		return inst

	def __repr__(self):
		args = ', '.join(repr(x) for x in self.v)
		return 'Vector({})'.format(args)

	def __len__(self):
		return len(self.v)

	def __getitem__(self, i):
		return self.v[i]

	def __add__(self, other):
		# Element-wise addition
		v = [x + y for x, y in zip(self.v, other.v)]
		return Vector.fromlist(v)

	def __sub__(self, other):
		# Element-wise subtraction
		v = [x - y for x, y in zip(self.v, other.v)]
		return Vector.fromlist(v)

	def __mul__(self, scalar):
		# Multiply by scalar
		v = [x * scalar for x in self.v]
		return Vector.fromlist(v)

	__rmul__ = __mul__

class Vector2:
	def __init__(self, x=0, y=0):
		self.x = x
		self.y = y

	def normalize(self):
		self.x /= self.magnitude
		self.y /= self.magnitude

	@property
	def magnitude(self):return ((self.x**2) + (self.y**2))**(1/2)

	@property
	def normalized(self):return Vector2(self.x/self.magnitude, self.y/self.magnitude)

	def __add__(self, other):return Vector2(self.x+other.x, self.y+other.y)

	def __sub__(self, other):return Vector2(self.x-other.x, self.y-other.y)

	def __mul__(self, other):return Vector2(self.x*other, self.y*other)

	def __div__(self, other):return Vector2(self.x/other, self.y/other)

	def __lt__(self, other):return self.magnitude < other.magnitude

	def __gt__(self, other):return self.magnitude > other.magnitude

	def __eq__(self, other):return self.magnitude == other.magnitude

	def __repr__(self):return f"Vector2({self.x}, {self.y})"

class Vector3:
	def __init__(self, x=0, y=0, z=0):
		self.x = x
		self.y = y
		self.z = z

	def normalize(self):
		self.x /= self.magnitude
		self.y /= self.magnitude
		self.z /= self.magnitude

	@property
	def magnitude(self):return ((self.x**2) + (self.y**2) + (self.z**2))**(1/2)

	@property
	def normalized(self):return Vector3(self.x/self.magnitude, self.y/self.magnitude, self.z/self.magnitude)

	def __add__(self, other):return Vector2(self.x+other.x, self.y+other.y, self.z+other.z)

	def __sub__(self, other):return Vector2(self.x-other.x, self.y-other.y, self.z-other.z)

	def __mul__(self, other):return Vector2(self.x*other, self.y*other, self.z*other.z)

	def __div__(self, other):return Vector2(self.x/other, self.y/other, self.z/other.z)

	def __lt__(self, other):return self.magnitude < other.magnitude

	def __gt__(self, other):return self.magnitude > other.magnitude

	def __eq__(self, other):return self.magnitude == other.magnitude

	def __repr__(self):return f"Vector2({self.x}, {self.y})"