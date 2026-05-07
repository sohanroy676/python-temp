#Importing Console and Settings

from console import Console
from settings import Settings

#Getting all the settings and configurations
# settings = Settings(__name__)
settings = Settings('')
vars_ = settings.getAllVars()
keys = settings.getKeys()
vars_["fgColor"], vars_["bgColor"], vars_["keys"] = [vars_["fgColor"]]*3, [vars_["bgColor"]]*3, keys

#Making the Console
Console = Console(**vars_)
Console.WriteLine("Using python 3.9.0 Interpreter")