from tkinter import *

def NewFile():
    print("New File!")

def OpenFile():
    print("Open File!")

def About():
    print("This is a simple example of a menu")

root = Tk()
root.title("Menu Example")

menu = Menu(root)
root.config(menu=menu)

fileMenu = Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=fileMenu)

fileMenu.add_command(label="New", command=NewFile)
fileMenu.add_command(label="Open", command=OpenFile)
fileMenu.add_separator()
fileMenu.add_command(label="Exit", command=root.quit)

insertMenu = Menu(menu, tearoff=0)
menu.add_cascade(label="Insert", menu=insertMenu)

insertMenu.add_command(label="Text", command=lambda: print("Insert Text"))
insertMenu.add_command(label="Picture", command=lambda: print("Insert Picture"))

helpMenu = Menu(menu, tearoff=0)
menu.add_cascade(label="Help", menu=helpMenu)

helpMenu.add_command(label="About...", command=About)

root.mainloop()
