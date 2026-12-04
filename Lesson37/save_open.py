from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("Codingal Text Editor")
window.geometry("600x500")
window.rowconfigure(0, minsize = 800, weight = 1)
window.columnconfigure(1, minsize = 800, weight = 1)

def openFile():
    file_path = askopenfilename(filetypes = [("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return

    txt_edit.delete(1.0, END)
    with open(file_path, "r") as input_file:
        text = input_file.read()
        txt_edit.insert(END, text)
        input_file.close()

    window.title("Codingal's Text Editor", file_path)

def saveFile():
    file_path = asksaveasfilename(defaultextension = "txt", filetypes = [("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return

    with open(file_path, "w") as output_file:
        text = txt_edit.get(1.0, END)
        output_file.write(text)
        output_file.close()

    window.title("Codingal's Text Editor", file_path)

txt_edit = Text(window)
fr_button = Frame(window, relief = RAISED, bd = 2)
btn_open = Button(fr_button, text = "Open", command = openFile)
btn_save = Button(fr_button, text = "Save", command = saveFile)
btn_open.grid(row = 0, column = 0, sticky = "ew", padx = 5, pady = 5)
btn_save.grid(row = 1, column = 0, sticky = "ew", padx = 5)
fr_button.grid(row = 0, column = 0, sticky = "ns")
txt_edit.grid(row = 0, column = 1, sticky = "nsew")
window.mainloop()


