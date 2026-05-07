'''Created on 19 August 2020, 07:46:26 PM'''

import tkinter as tk, random, os

randomNos = []
firstNum = 0
lastNum = 10

def generateNo():
	global randomNos
	if len(randomNos) > 9:
		del randomNos[0]
	randomNos.append(random.randint(firstNum,lastNum))
	numDisplay_label.config(font=("Courier", 50))
	numDisplay_label.place(relx=0.45, rely=0.16)
	numDisplay_label.config(text=randomNos[-1])

def increaseFirstNum():
	global firstNum
	firstNum += 1
	firstNum_label.config(text=firstNum)

def decreaseFirstNum():
	global firstNum
	firstNum -= 1
	firstNum_label.config(text=firstNum)

def increaselastNum():
	global lastNum
	lastNum += 1
	lastNum_label.config(text=lastNum)

def decreaselastNum():
	global lastNum
	lastNum -= 1
	lastNum_label.config(text=lastNum)

def setFirstNum():
	global firstNum
	firstNum = firstNum_input.get()
	firstNum_label.config(text=firstNum)
	try:
		firstNum = int(firstNum)
	except:
		print("Enter a Valid Number!!!")

def setLastNum():
	global lastNum
	lastNum = lastNum_input.get()
	lastNum_label.config(text=lastNum)
	try:
		lastNum = int(lastNum)
	except:
		print("Enter a Valid Number!!!")
	
def recordNums():
	global randomNos
	with open("random_nums.txt",'w') as f:
		for num in randomNos:
			num = str(num)
			f.write(num+',')

def showRecordedNums():
	if os.path.exists("random_nums.txt"):
		with open("random_nums.txt",'r') as f:
			tempNums = f.read()
			tempNums = tempNums.split(',')
			randomNos_temp = [x for x in tempNums if x.strip()]
		numDisplay_label.config(text=randomNos_temp,font=("Courier", 20))
		numDisplay_label.place(relx=0.01, rely=0.155)

def showHistory():
	global randomNos
	numDisplay_label.config(text=randomNos,font=("Courier", 20))
	numDisplay_label.place(relx=0.01, rely=0.155)

root = tk.Tk(className="Random Number Generator")
root.resizable(False, False)

canvas = tk.Canvas(root, bg="grey", width=500, height=500)
canvas.pack()

numDisplay_frame = tk.Frame(root, bg="white", width=400, height=100)
numDisplay_frame.place(relx=0.1, rely=0.1)

buttons_frame = tk.Frame(root, bg="white", width=200, height=170)
buttons_frame.place(relx=0.3, rely=0.6) 

firstNum_frame = tk.Frame(canvas, bg="white", width=100, height=100)
firstNum_frame.place(relx=0.15, rely=0.33)

lastNum_frame = tk.Frame(canvas, bg="white", width=100, height=100)
lastNum_frame.place(relx=0.65, rely=0.33)

generateNo_button = tk.Button(buttons_frame, text="Generate Random Number", bg="dark grey", command=generateNo)
generateNo_button.place(relx=0.13, rely=0.1)

recordNums_button = tk.Button(buttons_frame, text="Record Numbers", bg="dark grey", command=recordNums)
recordNums_button.place(relx=0.27, rely=0.3)

showRecordedNums_button = tk.Button(buttons_frame, text="Show recorded nums", bg="dark grey", command=showRecordedNums)
showRecordedNums_button.place(relx=0.22, rely=0.5)

showHistory_button = tk.Button(buttons_frame, text="Show History", bg="dark grey", command=showHistory)
showHistory_button.place(relx=0.32, rely=0.7)

increaseFirstNum_button = tk.Button(canvas, text="-", bg="dark grey", bd=10, command=decreaseFirstNum)
increaseFirstNum_button.place(relx=0.07, rely=0.39)

decreaseFirstNum_button = tk.Button(canvas, text="+", bg="dark grey", bd=10, command=increaseFirstNum)
decreaseFirstNum_button.place(relx=0.37, rely=0.39)

increaselastNum_button = tk.Button(canvas, text="-", bg="dark grey", bd=10, command=decreaselastNum)
increaselastNum_button.place(relx=0.57, rely=0.39)

decreaselastNum_button = tk.Button(canvas, text="+", bg="dark grey",bd=10, command=increaselastNum)
decreaselastNum_button.place(relx=0.87, rely=0.39)

setFirstNum_button = tk.Button(canvas, text="set", bg="dark grey", command=setFirstNum)
setFirstNum_button.place(relx=0.38, rely=0.535)

setFirstNum_button = tk.Button(canvas, text="set", bg="dark grey", command=setLastNum)
setFirstNum_button.place(relx=0.88, rely=0.535)

title_lable = tk.Label(canvas, text="Random Number Generator", fg="white", bg="black", font=("Courier", 20))
title_lable.place(relx=0.125, rely=0.015)

numDisplay_label = tk.Label(numDisplay_frame, text=0, fg="black", bg="white", font=("Courier", 50))
numDisplay_label.place(relx=0.1, rely=0.1)

firstNum_label = tk.Label(firstNum_frame, text=firstNum, fg="black", bg="white",font=("Courier", 40))
firstNum_label.place(relx=0.1, rely=0.155)

lastNum_label = tk.Label(lastNum_frame, text=lastNum, fg="black", bg="white",font=("Courier", 40))
lastNum_label.place(relx=0.1, rely=0.15)

firstNum_input = tk.Entry(canvas)
firstNum_input.grid(row=0, column=1)
firstNum_input.place(relx=0.127, rely=0.54)

lastNum_input = tk.Entry(canvas)
lastNum_input.grid(row=0, column=1)
lastNum_input.place(relx=0.627, rely=0.54)


root.mainloop()