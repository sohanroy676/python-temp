class Array:
	def __init__(self, *args):
		self.__type = None
		self.__typeInStr = ""
		self.__array = []
		if len(args) == 1 and (isinstance(*args, list) or isinstance(*args, tuple)):self.__makeArray(*args[0])
		else:self.__makeArray(*args)
		self.__len = len(self.__array)

	def __makeArray(self, *arg):
		if len(arg) == 2 and arg[1] in [int, float, str, bool]:
			if arg[1] == int or arg[1] == float: self.__array = [arg[1](0)]*arg[0]
			elif arg[1] == str or arg[1] == bool:self.__array = [arg[1]('')]*arg[0]
			self.__type = arg[1]
			self.__typeInStr = {int:"int", float:"float", str:"str", bool:"bool"}[self.__type]

		elif len(arg) > 0:
			self.__type = type(arg[0])
			self.__typeInStr = {int:"int", float:"float", str:"str", bool:"bool"}[self.__type]
			for i in arg:
				if type(i) == self.__type:self.__array.append(i)
				else:raise ValueError("Array() requires all the arguments to be of the same type")

		else:raise TypeError("Array() requires atleast 1 positional argument")

	@property
	def Length(self):return self.__len

	def Count(self, val):return self.__array.count(val)

	def Copy(self):return Array(*self.__array)

	def Reverse(self):self.__array = self.__array[::-1]

	def Index(self, ele):return self.__array.index(ele)

	def Sort(self, key=None, reverse=False):self.__array.sort(key=key, reverse=reverse)

	def Contains(self, val):val in self.__array

	def __getitem__(self, i):return self.__array[i]

	def __setitem__(self, index, val):
		if isinstance(val, self.__type):self.__array[index] = val
		else:raise ValueError("Cannot add values different than the type of the Array")

	def __add__(self, other):
		result = 0
		if isinstance(other, int):result = [x + other for x in self.__array]
		elif isinstance(other, Array):result = [self.__array[i]+other.__array[i] for i in range(self.__len)]
		else:raise ValueError
		return Array(*result)

	def __sub__(self, other):
		result = 0
		if isinstance(other, int):result = [x - other for x in self.__array]
		elif isinstance(other, Array):result = [self.__array[i]-other.__array[i] for i in range(self.__len)]
		else:raise ValueError
		return Array(*result)

	def __mul__(self, other):
		result = 0
		if isinstance(other, int):result = [x * other for x in self.__array]
		elif isinstance(other, Array):result = [self.__array[i]*other.__array[i] for i in range(self.__len)]
		else:raise ValueError
		return Array(*result)

	def __div__(self, other):
		result = 0
		if isinstance(other, int):result = [x / other for x in self.__array]
		elif isinstance(other, Array):result = [self.__array[i]/other.__array[i] for i in range(self.__len)]
		else:raise ValueError
		return Array(*result)

	def __rdiv__(self, other):
		result = 0
		if isinstance(other, int):result = [other / i for x in self.__array]
		elif isinstance(other, Array):result = [other.__array[i]/self.__array[i] for i in range(self.__len)]
		else:raise ValueError
		return Array(*result)

	def __rsub__(self, other):
		result = 0
		if isinstance(other, int):result = [other - i for x in self.__array]
		elif isinstance(other, Array):result = [other.__array[i]-self.__array[i] for i in range(self.__len)]
		else:raise ValueError
		return Array(*result)

	__radd__ = __add__
	__rmul__ = __mul__

	def __str__(self):return self.__repr__()

	def __bool__(self):
		for i in self.__array:
			if i != 0:return False
		return True

	def __ne__(self, other):return self != other

	def __repr__(self):
		args = ', '.join(repr(x) for x in self.__array)
		return f"Array<{self.__typeInStr}>({args})"
