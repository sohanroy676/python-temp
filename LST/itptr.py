import customtkinter as ctk

root = ctk.CTk()
root.title("Python Interpreter")
root.geometry("500x500")

command = ctk.CTkEntry(root)
command.pack()

button = ctk.CTkButton(root, text = "Execute", command = lambda: exec(command.get()))
button.pack()


root.mainloop()