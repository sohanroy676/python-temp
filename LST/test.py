import tkinter as tk

from tkinter import ttk, filedialog as fd

root = tk.Tk()

root.title("Learning")

root.geometry("720x640")
f = tk.Frame(master = root, background = "grey", padx = 20, pady=20)

f.pack()
label = tk.Label(f, text = "Learning Tkinter", bg="black", fg = "white")

label.grid(row = 0, column = 0)
e = tk.Entry(f); e.grid()
button = tk.Button(f, text = "Print Entry", command = lambda: print(e.get()))

button.grid(row = 0, column = 1)
c = tk.Checkbutton(f, text = "check", command = lambda: print(e.get()))

c.grid()
c1 = ttk.Combobox(state = "readonly", values = ["Python", "C", "Javascript"])

c1.pack()
img = tk.PhotoImage(file='D:\Programming\Python\LST\B_Knight.png')

tk.Label(root, image=img).pack()
file = fd.askopenfile(mode='r')
print(file.name)
root.mainloop()