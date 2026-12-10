from tkinter import *

root = Tk()
root.title("Main")
root.geometry("400x300")

def topwin():
    top = Toplevel()
    top.geoetry("180x100")
    top.title("Toplevel")

    lbl = Label(top, text = "This is a toplevel window")
    lbl.pack()

label = Label(root, text = "This is a root window")
btn = Button(root, text = "Click to open another window", command = topwin)

label.pack()
btn.pack()

root.mainloop()