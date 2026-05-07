'''Created on 03 December 2019, 09:28:44 PM'''

import tkinter as tk #Importing the tkinter module to make the calculator

#Making the root/ Main Window of the calculator
root = tk.Tk(className="Calculator")
root.resizable(False, False)

#Making the canvas to place all the things and give a background colour
canvas = tk.Canvas(root, bg="grey", width=500, height=500)
canvas.pack()

#Global Variables
calculations = ""
output = 0
#-----------------------------------------------FUNCTIONS------------------------------------------------------------------
#Function for taking the input
def takeInput(a):
     global calculations 
     calculations += a
     inputNum_label.config(text=calculations)

#Function for giving the output
def giveOutput():
     global output, calculations
     b = calculations.split(' ')
     output = calculate(b)
     calculations = output
     outputNum_label.config(text=output)
     inputNum_label.config(text=calculations)

#Function for calculating the output
def calculate(b):
     noadd = False #Checks if there are no additions left
     nosub = False #Checks if there are no Suntractions left
     nomul = False #Checks if there are no Multiplications left
     nodiv = False #Checks if there are no Divisions left
     completed = False #Checks if all the operations are completed
     while not completed: #Loop for calculating
          if len(b) > 1: #Makes sure that there is atleast 1 element in the list
               for i in range(0, len(b)-1):
                    if i < len(b):
                         if b[i] == '/': #Division
                              r = float(b[i-1]) / float(b[i+1])
                              b[i-1] = str(r)
                              b[i] = ' '
                              b[i+1] = ' '
                              b.remove(' ')
                              b.remove(' ')

                         elif b[i] == '*' and nodiv: #Multiplications
                              r = float(b[i-1]) * float(b[i+1])
                              b[i-1] = str(r)
                              b[i] = ' '
                              b[i+1] = ' '
                              b.remove(' ')
                              b.remove(' ')

                         elif b[i] == '+' and nomul: #Addition
                              r = float(b[i-1]) + float(b[i+1])
                              b[i-1] = str(r)
                              b[i] = ' '
                              b[i+1] = ' '
                              b.remove(' ')
                              b.remove(' ')
                              

                         elif b[i] == '-' and noadd: #Subtractions
                              r = float(b[i-1]) - float(b[i+1])
                              b[i-1] = str(r)
                              b[i] = ' '
                              b[i+1] = ' '
                              b.remove(' ')
                              b.remove(' ')

                         #Checking if any operations are left
                         if not '+' in b: noadd = True
                         if not '-' in b: nosub = True
                         if not '*' in b: nomul = True
                         if not '/' in b: nodiv = True

                         if noadd and nosub and nomul and nodiv: completed = True
          elif len(b) == 1: break
     #Seeing it the decimal can be removed
     c = b[0]
     c = c.split('.')
     if c[-1] == '0': return c[0]
     else: return b[0]

#Function for clearing the input and output
def clearIO():
     global calculations
     calculations = ""
     inputNum_label.config(text=0)
     outputNum_label.config(text=0)

#Function for giving the Absolute value
def absValue():
     global output, calculations
     if float(output) < 0:
          try:
               output = str(int(output) * -1)
          except ValueError:
               output = str(float(output) * -1)
          calculations = output
          inputNum_label.config(text=calculations)
          outputNum_label.config(text=output)

#Function for the backspace
def backspace():
     global calculations
     b = ''
     for i in range(0, len(calculations)-1):
          b += calculations[i]
     if len(b) < 1: b = '0'
     calculations = b
     inputNum_label.config(text=calculations)

#Function for the backspace
def delete():
     global calculations
     b = ''
     for i in range(1, len(calculations)):
          b += calculations[i]
     if len(b) < 1: b = '0'
     calculations = b
     inputNum_label.config(text=calculations)

#Function for alternating the signs
def alternateSign():
     global output, calculations
     output = str(float(output) * -1)
     calculations = output
     inputNum_label.config(text=calculations)
     outputNum_label.config(text=output)

#------------------------------------------------FRAMES-----------------------------------------------------------
#Frame for display for output
numDisplay_frame = tk.Frame(root, bg="white", width=400, height=100)
numDisplay_frame.place(relx=0.1, rely=0.1)

#Frame for all the buttons
buttons_frame = tk.Frame(root, bg="white", width=400, height=280)
buttons_frame.place(relx=0.1, rely=0.4)

#---------------------------------------------------LABELS-----------------------------------------------------------
#Label for input
inputNum_label =tk.Label(numDisplay_frame, text=0, fg="black", bg="white", font=("Courier", 20))
inputNum_label.place(relx=0.01,rely=0.01)

#Label for output
outputNum_label =tk.Label(numDisplay_frame, text=output, fg="black", bg="white", font=("Courier", 40))
outputNum_label.place(relx=0.01,rely=0.4)

#Label for Title
title_label =tk.Label(canvas, text="CALCULATOR", fg="black", bg="grey", font=("Courier", 40))
title_label.place(relx=0.2,rely=0.001)

#-----------------------------------------------BUTTONS--------------------------------------------------------
#Button for the number '1'
num1_button = tk.Button(buttons_frame, text=" 1 ", bg="dark grey", bd=10, command=lambda:takeInput('1'))
num1_button.place(relx=0.33, rely=0.2)

#Button for the number '2'
num2_button = tk.Button(buttons_frame, text=" 2 ", bg="dark grey", bd=10, command=lambda:takeInput('2'))
num2_button.place(relx=0.47, rely=0.2)

#Button for the number '3'
num3_button = tk.Button(buttons_frame, text=" 3 ", bg="dark grey", bd=10, command=lambda:takeInput('3'))
num3_button.place(relx=0.61, rely=0.2)

#Button for the number '4'
num4_button = tk.Button(buttons_frame, text=" 4 ", bg="dark grey", bd=10, command=lambda:takeInput('4'))
num4_button.place(relx=0.33, rely=0.4)

#Button for the number '5'
num5_button = tk.Button(buttons_frame, text=" 5 ", bg="dark grey", bd=10, command=lambda:takeInput('5'))
num5_button.place(relx=0.47, rely=0.4)

#Button for the number '6'
num6_button = tk.Button(buttons_frame, text=" 6 ", bg="dark grey", bd=10, command=lambda:takeInput('6'))
num6_button.place(relx=0.61, rely=0.4)

#Button for the number '7'
num7_button = tk.Button(buttons_frame, text=" 7 ", bg="dark grey", bd=10, command=lambda:takeInput('7'))
num7_button.place(relx=0.33, rely=0.6)

#Button for the number '8'
num8_button = tk.Button(buttons_frame, text=" 8 ", bg="dark grey", bd=10, command=lambda:takeInput('8'))
num8_button.place(relx=0.47, rely=0.6)

# Button for the number '9'
num9_button = tk.Button(buttons_frame, text=" 9 ", bg="dark grey", bd=10, command=lambda:takeInput('9'))
num9_button.place(relx=0.61, rely=0.6)

#Button for the number '0'
num0_button = tk.Button(buttons_frame, text=" 0 ", bg="dark grey", bd=10, command=lambda:takeInput('0'))
num0_button.place(relx=0.47, rely=0.8)

#Button for the output '='
equals_button = tk.Button(buttons_frame, text="=", bg="dark grey", bd=10, command=lambda:giveOutput())
equals_button.place(relx=0.89, rely=0.8)

#Button for the '+' operator
add_button = tk.Button(buttons_frame, text=" + ", bg="dark grey", bd=10, command=lambda:takeInput(' + '))
add_button.place(relx=0.75, rely=0.8)

#Button for the '-' operator
subtract_button = tk.Button(buttons_frame, text=" - ", bg="dark grey", bd=10, command=lambda:takeInput(' - '))
subtract_button.place(relx=0.75, rely=0.6)

#Button for the '*' operator
multiply_button = tk.Button(buttons_frame, text=" x ", bg="dark grey", bd=10, command=lambda:takeInput(' * '))
multiply_button.place(relx=0.75, rely=0.4)

#Button for the '/' operator
divide_button = tk.Button(buttons_frame, text=" / ", bg="dark grey", bd=10, command=lambda:takeInput(' / '))
divide_button.place(relx=0.75, rely=0.2)

#Button for the clearing
clear_button = tk.Button(buttons_frame, text=" C ", bg="dark grey", bd=10, command=clearIO)
clear_button.place(relx=0.327, rely=0.01)

#Button for the absolute value
clear_button = tk.Button(buttons_frame, text="|x|", bg="dark grey", bd=10, command=absValue)
clear_button.place(relx=0.885, rely=0.6)

#Button for the decimal point '.'
decimal_button = tk.Button(buttons_frame, text=" . ", bg="dark grey", bd=10, command=lambda:takeInput('.'))
decimal_button.place(relx=0.61, rely=0.8)

#Button for the backspace
decimal_button = tk.Button(buttons_frame, text="<x]", bg="dark grey", bd=10, command=backspace)
decimal_button.place(relx=0.465, rely=0.01)

#Button for the delete
decimal_button = tk.Button(buttons_frame, text="[x>", bg="dark grey", bd=10, command=delete)
decimal_button.place(relx=0.61, rely=0.009)

#Button for the alternating btw positive annd negetive number '+/-'
decimal_button = tk.Button(buttons_frame, text="+/-", bg="dark grey", bd=10, command=alternateSign)
decimal_button.place(relx=0.322, rely=0.8)

root.mainloop()