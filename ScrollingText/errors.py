class Errors:
	def __init__(self, errorName, details, quit=True):
		self.errorName = errorName
		self.details = details
		self.displayError()
		if quit:exit()

	def displayError(self):print(f"\n{self.errorName}: {self.details}")

class DuplicateOptionError(Errors):
	def __init__(self, optionName):
		details = f"Option '{optionName}' already exists.\nIf you want to change the values the use 'changeSpeeds' command."
		super().__init__("DuplicateOptionError", details)

class NoOptionError(Errors):
	def __init__(self, optionName):
		details = f"Option '{optionName}' dosen't exists.\nIf you want to add the values the use 'addSpeedOptions' command."
		super().__init__("NoOptionError", details)

class NoAttributesError(Errors):
	def __init__(self, attributes):
		details = f"One or all attributes in '{attributes}' don't exists.\nCheck the names of the attributes"
		super().__init__("NoAttributeError", details)

class InvalidNameError(Errors):
	def __init__(self, optionName):
		details = f"Name '{optionName}' is an Invalid name for a Speed Option.\nRemove any '=' signs."
		super().__init__("InvalidNameError", details)

class InvalidValueError(Errors):
	def __init__(self, optionName, optionValue, maxSpeed):
		details = f"'{optionName}' cannot have a value of '{optionValue}'.\n"
		details += f"Use a valid Float/Int Value between 1-{maxSpeed}" if isinstance(maxSpeed, int) else f"Use any Value from these: {maxSpeed}"
		super().__init__("InvalidValueError", details)

class InvalidAnswerError(Errors):
	def __init__(self, answer, ansAsIndex=True):
		details = f"Answer '{answer}' is Invalid.\nChoose the correct option " 
		details += "Number" if ansAsIndex else "Name"
		super().__init__("InvalidAnswerError", details)

class InvalidKeyError(Errors):
	def __init__(self, key):
		details = f"Key {key} is Invalid.\nChoose only an Alphabet or a Number"
		super().__init__("InvalidKeyError", details, quit=False)

class InvalidColorError(Errors):
	def __init__(self, color):
		details = f"Color {color} is Invalid.\nChoose a list/tuple with 3 integers between and including 0-255"
		super().__init__("InvalidColorError", details)