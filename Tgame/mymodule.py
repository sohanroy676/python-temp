# Importing
import sys

# pi variable
pi = 3.14159265359

#===============================================GENERAL STUFF=================================================#

def abs(x):#Any number
	'''Returns the absolute value of the given number'''
	if x < 0:x *= -1
	return x

def pow(base, power):#Base, Power
	'''Returns value of the base raised to power'''
	return (base**power)

def sq(x): #Any number
	'''Returns the square of the given number'''
	return (x**2)

def cube(x): #Any number
	'''Returns the cube of the given number'''
	return (x**3)

def sqrt(x):#Anynumber
	'''Returns the square root of the given number'''
	return (x**.5)

def cubert(x):#Anynumber
	'''Returns the cube root of the given number'''
	return (x**(1/3))

def receprocal(x): #Any number
	'''Returns the receprocal of the given number i.e (1/number)'''
	return pow(x,-1)

def percentage(x, y): #Part, Total
	'''Returns the percentage of the given number out of the given total'''
	return (x/y)*100

def fromPercent(x,y): #Percent, Total
	'''Returns the number from percentage and total'''
	return (x/100)*y
		  
def factorial(x):
	'''Returns the factorial (x!) of the given number'''
	if x < 0:raise ValueError('arg should be >= 0')
	elif x == 0 or x == 1:return 1
	else:return x * factorial(x-1)

def ceil(x): #Any number
	'''Rounding up the given number'''
	return int(x) if x % 1 == 0 else int(x) + 1

def floor(x): #Any number
	'''Rounding down the given number'''
	return int(x)

def round(x): #Any number
	'''Rounding the giver number'''
	return ceil(x) if x % 1 > 0.44444444444444444 else floor(x)

#===============================from REAL NUMBERS chapter=======================================#

def factors(x):
	'''Returns the factors of the given number'''
	factors = []
	for i in range(1, int(x/2)+1):
		if x % i == 0:factors.append(i)
	factors.append(x)
	return factors

def commonFactors(*nums):
	'''Returns the common factors of the given numbers'''
	factors = [set(factors(i)) for i in nums]
	commonFactors = factors[0].intersection(factors[1])
	for i in range(2, len(factors)):commonFactors = commonFactors.intersection(factors[i])
	return list(commonFactors)

def HCF(*nums):
	'''Returns the Highest Fommon Factor of the given numbers'''
	commonFactors = getCommonFactors(*nums)
	return int(max(commonFactors))

def euclidHCF(x, y):
	r = x % y
	if r == 0:return y
	return euclidHCF(y, r)

def getLCM(*nums):
	'''Returns the Least Common Multiple of the given numbers'''
	if len(nums) == 2:return int((nums[0]*nums[1])/getHCF(*nums))
	else:
		newNums = []
		if len(nums) % 2 == 0:
			for i in range(0, len(nums)-1, 1):newNums.append(getLCM([nums[i], nums[i+1]]))
		else:
			for i in range(0, len(nums)-2, 1):newNums.append(getLCM([nums[i], nums[i+1]]))
			newNums.append(nums[-1])
	return int(getLCM(newNums))

def isPrime(x): #Any number
	'''Returns if the given number is prime or not'''
	return x > 1 and len(factors(x)) == 2

def primeFactors(x): #Any number
	'''Returns the prime factors of the given number'''
	return [f for f in factors(x) if isPrime(f)]

def primeFactorisation(x): #Any number
	'''Returns the Prime Factorisation (done with the tree method) of the given number'''
	pf = []
	f1 = primeFactors(x)[0]
	f2 = x // f1
	if isPrime(f1):pf.append(f1)
	else:
		for i in primeFactorisation(f1):pf.append(i)
	if isPrime(f2):pf.append(f2)
	else:
		for i in primeFactorisation(f2):pf.append(i)
	return pf

def isRecurring(x):
	'''Checks if the given number has a recurring decimal value'''
	dec = str(x).split('.')[1]
	if len(set(dec)) == 1:return True, dec[0]
	l = ''
	i = 0
	while i < len(dec):
		if l != '' and dec[i:i+len(l)] == l:i += len(l)
		else:
			l += dec[i]
			i += 1
	return len(l) < len(dec), l

def rationalize(x): #Any rational number
	b, l = isRecurring(x)
	if b:
		n, d = (int(l) - int(x//1)), (10*len(l)-1)
		hcf = HCF(n, d)
		return n//hcf, d//hcf

def rationalize2(x):
	a = str(x).split('.')
	n, d = int(''.join(a)), 10*len(a[1])
	hcf = HCF(n, d)
	return n//hcf, d//hcf

#========================================From Algebra==========================================

def discriminant(a,b,c):
	return sq(b) - 4 * a * c

def quadRoots(a,b,c): #Coeffitient of x square, Coeffitient of x, Constant
	# Finds the roots of a quadratic equation
	d = discriminant(a, b, c)
	if d > 0:return (-(b) + sqrt(d))/2 * a, (-(b) - sqrt(d))/2 * a
	elif d == 0:return (-(b) + sqrt(d))/2 * a, (-(b) + sqrt(d))/2 * a
	else:return None, None

def numOfRealRoots(a, b, c):
	d = discriminant(a, b, c)
	if d > 2:return 2
	elif d == 0:return 1
	return 0

def numOfSolutions(a1, b1, c1, a2, b2, c2):
	if a1/a2 != b1/2:return 1
	elif b1/b2 == c1/c2:return float("inf")
	return 0

def solve(a1, b1, c1, a2, b2, c2):return (b1*c2-b2*c1)/(a1*b2-a2*b1), (c1*a2-c2*a1)/(a1*b2-a2*b1) if numOfSolutions(a1, b1, c1, a2, b2, c2) == 1 else None

def divide(dividend, divisor):
	divisorDegree = len(divisor) - 1
	dividendDegree = len(dividend) - 1
	dif = dividendDegree - divisorDegree
	q = dividend[0]//divisor[0]
	qLst = [q]
	newLst = []
	for i in range(len(dividend)):
		if i < len(divisor):
			r = dividend[i]-(q*divisor[i])
			if r != 0 or len(newLst) != 0:newLst.append(r)
		else:newLst.append(dividend[i])
	if len(divisor) > len(newLst):return qLst
	for i in divide(newLst, divisor):qLst.append(i)
	return qLst

#===========================from ARITHMETIC PROGRESSION chapter==================================================================

def APList(a,d,n): #Starting number, the common difference, numbers of terms
	# Gives the list of Arithmetic Progression of a number
	return [a + i*d for i in range(n)]

def APSum(a,d,n): #Starting number, the common difference, numbers of terms
	# Adds the number in Arthmetic Progression for a certain number of times
	return (n/2)*(2*a + (n - 1)*d)

def APSubtract(a,d,n): #Starting number, the common difference, numbers of terms
	# Subtracts the number in Arthmetic Progression for a certain number of times
	aplist = APList(a,d,n)
	b = aplist[-1]
	for ap in aplist[:-1]:b -= ap
	return b

def APMultiply(a,d,n): #Starting number, the common difference, numbers of terms
	# Multiplies the number in Arthmetic Progression for a certain number of times
	aplist = APList(a,d,n)
	b = 1
	for ap in aplist:b *= ap
	return b

def APDivide(a,d,n): #Starting number, the common difference, numbers of terms
	# Divides the number in Arthmetic Progression for a certain number of times
	aplist = APList(a,d,n)
	b = aplist[-1]
	for ap in aplist[:-1]:b /= ap
	return b

#==============================from COORDINATE GEOMETRY chapter=============================================================

def distanceSq(x1,y1,x2,y2): #Coordinates of the first point, Coordinates of the second point
	# Finding the distance between 2 co-ordinates
	return sq(x2-x1)+sq(y2-y1)

def distance(x1,y1,x2,y2): #Coordinates of the first point, Coordinates of the second point
	# Finding the distance between 2 co-ordinates
	return sqrt(distanceSq(x1, y1, x2, y2))

def sectionFormula(x1,y1,x2,y2,m1,m2): #Coordinates of the first point, Coordinates of the second point, Ratio in which the point divides the linesegment
	# Finding the point which divides the line in the raitio m1:m2
	x = ((m1*x2) + (m2*x1))/(m1+m2)
	y = ((m1*y2) + (m2*y1))/(m1+m2)
	return x,y

def triangleAreaFormula(x1,y1,x2,y2,x3,y3): #Coordinates of the first point, Coordinates of the second point, Coordinates of the third point of a Triangle
	# Finding the area of triangle 
	return abs((1/2)*((x1*(y2-y3)) + (x2*(y3-y1)) + (x3*(y1-y2))))

#===========================from AREAS AND VOLUMES chapter====================================================================

#--------------------For 2D Shapes-----------------------------------------------------------------------------------------------------------------------------------------

# Areas
def arParallogram(x,y): #Length, Breadth
	# Finds the area of a Parallogram. Can be used to find area of a Rhombus, Rectangle and Square as they are other types of Parallogram.
	return x*y

def arTrap(x,y,z): #First parallel side, Second parallel sides, Height
	# Find the area of a Trapizium
	return (1/2)*z*(x+y)

def arTriange(x,y,z): #3 sides of a triangle
	# Finds the area of a triangles
	s = (x+y+z)/2
	return mymath.abs(mymath.sqrt(s*(s-x)*(s-y)*(s-z)))

def arCircle(x): #Radius
	# Finds the area of a circle
	return pi*x

# Perimeters
def periParallogram(x,y): #Length, Breadth
	# Finds the Perimeter of a Parallogram and can also be used for a rectangle
	return 2*(x+y)

def perisq(x): #Side
	# Finds the Perimeter of a Square and can also be used for a Rhombus
	return 4*x

def periQuad(w,x,y,z): #4 sides of a Quadralateral
	# Finds the Perimeter of any quadrilateral i.e a shape that has 4 sides
	return w+x+y+z

def periTriangle(x,y,z): #3 sides of a Triangle
	# Finds the Perimeter of a Triangle
	return x+y+z

def periCircle(x): #Radius
	# Finds the Perimeter of a circle
	return 2*pi*x

#----------No One Might Use This------------------------
def periCuboid(x,y,z): #Lenght, Breadth, Height    |
	# Finds the Petimeter of a Cuboid               | 
	return 4*(x+y+z) #                                       |
#------------------------------------------------------------------

#-----------------------------For 3D Shapes------------------------------------------------------------------------------------------------------------------

# Total Surface Areas
def tsaCuboid(x,y,z): #Lenght, Breadth, Height
	# Finds the Total Surface Area of a Cuboid
	return 2*(x*y + y*z + x*z)

def tsaCylinder(x,y): #Radius, Height
	# Finds the Total Surface Area of a Cylinder
	return 2*pi*x*(x+y)

def saSphere(x): #Radius
	# Finds the Surface Area of a Sphere
	return 4*pi*mymath.sq(x)

def tsaCone(x,y): #Radius, Slant height
	# Finds the Total Surface Area of a Cone
	return pi*x*(y+x)

# Lateral Surface Areas
def lsaCuboid(x,y,z): #Lenght, Breadth, Height
	# Finds the Lateral Surface Area of a Cuboid
	return 2*(x*z + y*z)

def lsaCylinder(x,y): #Radius, height
	# Finds the Lateral Surface Area of a Cylinder
	return 2*pi*x*y

def lsaCone(x,y): #Radius, Slant height
	# Finds the Latera Surface Area of a Cone
	return pi*x*y

# Volumes
def volcuboid(x,y,z): #Lenght, Breadth, Height
	# Finds the Volume of a Cuboid
	return x*y*z

def volcylinder(x,y): #Radius, Height
	# Finds the Volume of a Cylinder
	return pi*mymath.sq(x)*y

def volSphere(x): #Sphere
	# Finds the Volume of a Sphere 
	return (4/3)*pi*mymath.cube(x)

def volCone(x,y): #Radius, Height
	# Finds the Volume of a Cone
	return pi*mymath.sq(x)*(y/3)