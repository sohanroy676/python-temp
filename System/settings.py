class Settings:
	def __init__(self, filepath="", seperators={"var":'\n', "type":':', "value":'='}):
		if filepath == "":
			self.configFile = "config.env"
			self.keysFile = "keys.txt"
		else:
			self.configFile = filepath + "\\config.env"
			self.keysFile = filepath + "\\keys.txt"
		self.seperators = seperators

	def getVar(self, varLine):
		name, typeVal = varLine.split(self.seperators["type"], 1)
		type_, val = typeVal.split(self.seperators["value"], 1)
		var = [name.strip(), self.getValue(type_, val)]
		return var

	def getValue(self, type_, val_):
		val = None
		type_ = type_.strip()
		val_ = val_.strip()
		if type_ == "int":val = int(val_)
		elif type_ == "float":val = float(val_)
		elif type_ == "str":val = str(val_)
		elif type_ == "bool":val = bool(val_)
		return val

	def getAllVars(self):
		vars_ = {}
		with open(self.configFile, 'r') as f:
			for i in f.read().split(self.seperators["var"]):
				var = self.getVar(i.strip())
				vars_[var[0]] = var[1]
			f.close()
		return vars_

	def getKeys(self):
		keys = {}
		with open(self.keysFile, 'r') as f:
			for i in f.read().split('\n'):
				name, val = i.split('-')
				keys[name] = int(val)
			f.close()
		return keys