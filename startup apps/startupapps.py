import tkinter as tk
from tkinter import filedialog, Text
import os

apps = []

if os.path.isfile("save.txt"):
	try:
		with open("save.txt",'r') as f:
			tempApps = f.read()
			tempApps = tempApps.split(',')
			apps = [x for x in tempApps if x.strip()]
	except ValueError:
		os.remove("save.txt")

def addFiles():
	fileName = filedialog.askopenfilename(initialdir="/", title="Select Files", filetypes=(("Executables","*.exe"),("All Files","*.*")))
	for widget in frame.winfo_children():
		widget.destroy()

	apps.append(fileName)
	for app in apps:
		label = tk.Label(frame, text=app, bg="grey")
		label.pack()

def runFiles():
	for app in apps:
		os.startfile(app)

def clearFiles():
	global apps
	for widget in frame.winfo_children():
		widget.destroy()
		del apps
		apps = []

root = tk.Tk(className="StartUp Apps")

canvas = tk.Canvas(root, bg="#263D42", width=500, height=500)
canvas.pack()

frame = tk.Frame(root, bg="#00FFFF")
frame.place(relwidth=0.85, relheight=0.76, relx=0.07, rely=0.07)

open_file = tk.Button(root, text="Open File", command=addFiles ,bg="#263D42", fg="white")
open_file.pack()

run_file = tk.Button(root, text="Run Apps", command=runFiles ,bg="#263D42", fg="white")
run_file.pack()

clearAll = tk.Button(root, text="Clear All Files", command=clearFiles ,bg="#263D42", fg="white")
clearAll.pack()


for app in apps:
	label = tk.Label(frame, text=app)
	label.pack()

root.mainloop()

with open("save.txt",'w') as f:
	for app in apps:
		f.write(app + ',')