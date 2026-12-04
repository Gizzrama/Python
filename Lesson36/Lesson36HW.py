#Prompt: In this assignment, you will build an After-School Routine Checker using Python and Tkinter. 
#You will create a simple app that responds when you type a task, click the routine area, or press a button. 
#The app will display the last character you typed, react to a mouse click, show a warning when no task is entered,
#and display the next task in your routine.

from tkinter import *

root = Tk()
root.title("After-School Routine Checker")
root.geometry("300x300")

routine = ["reading", "homework", "eating", "sleeping"]
index = 0
lbl = Label(root, text = "After-School Routine Checker")
lbl.pack(pady = 15)

task_lbl = Label(root, text = "Enter your task: ")
task_lbl.pack()
task_entry = Entry(root, width = 30)
task_entry.pack(pady = 5)
last_char_lbl = Label(root, text = "Last character typed: ")
last_char_lbl.pack(pady = 5)

def OnKeyRelease(event):
    text = task_entry.get()

    if text:
        last_char = text[-1]
        last_char_lbl.config(text = "Last charcter typed: ", last_char)

    else:
        last_char_lbl.config(text = "Last Character Typed: None")


        


