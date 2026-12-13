import tkinter as tk
from tkinter import filedialog
import ctypes
import os
import sys

try:
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except:
    try:
        ctypes.windll.user32.SetProcessDPIAware()
    except:
        pass

# setup\

# - variables

filename = 'Untitled'
textfont = 'Consolas'
textsize = 11
isnew = True

# - window settings

root = tk.Tk()
root.title(filename + " - Notepad")
menu = tk.Menu(root)

# icon loading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

try:
    if getattr(sys, 'frozen', False):
        ICON_PATH = os.path.join(sys._MEIPASS, "icon.ico")
    else:
        ICON_PATH = os.path.join(BASE_DIR, "icon.ico")

    root.iconbitmap(ICON_PATH)

except Exception as error:
    print("Icon loading error:", error)

# functions:

# save open

def openfile():
    global filename
    global isnew

    filename = filedialog.askopenfilename()

    if filename == "":
        return

    isnew = False
    root.title(filename + " - Notepad")

    file = open(filename, 'r')
    cont = file.read()
    text.delete(1.0, 'end')
    text.insert(1.0, cont)
    file.close()

def save():
    global filename
    global isnew

    if isnew:
        filename = filedialog.asksaveasfilename(
            defaultextension='.txt',
            filetypes=[
                ('Text Documents','.txt'),
                ('All files','*')
                ]
        )

        if filename == "":
            return

        file = open(filename, 'w')
        getc = text.get("1.0", "end-1c")
        file.write(getc)
        file.close()

        root.title(filename + " - Notepad")
        isnew = False

    else:
        file = open(filename, 'w')
        getc = text.get("1.0", "end-1c")
        file.write(getc)
        file.close()

def saveas():
    global filename
    filename = filedialog.asksaveasfilename(
        defaultextension='.txt',
        filetypes=[
            ('Text Documents','.txt'),
            ('All files','*')
            ]
        )

    if filename == "":
        return

    file = open(filename, 'w')
    getc = text.get("1.0", "end-1c")
    file.write(getc)
    file.close()
    root.title(filename + " - Notepad")

# new and new window

def new():
    global isnew
    global filename
    isnew = True
    filename = 'Untitled'
    root.title(filename + " - Notepad")
    text.delete(1.0, 'end')

# fonts menu

# elements

# root

file_menu = tk.Menu(menu, tearoff=0)

file_menu.add_command(
    label="New",
    accelerator="Ctrl+N",
    command=new
)

file_menu.add_command(
    label="New Window",
    accelerator="Ctrl+Shift+N",
    command=lambda: print('hello')
)

file_menu.add_command(
    label="Open...",
    accelerator="Ctrl+O",
    command=openfile
)

file_menu.add_command(
    label="Save",
    accelerator="Ctrl+S",
    command=save
)

file_menu.add_command(
    label="Save As...",
    accelerator="Ctrl+Shift+S",
    command=saveas
)

file_menu.add_separator()

file_menu.add_command(
    label="Exit",
    command=root.destroy
)

text = tk.Text(
    root,
    font=(textfont, textsize)
)

edit_menu = tk.Menu(menu, tearoff=0)

edit_menu.add_command(
    label="Under construction",
    command=lambda: print("Coming soon!")
)

# render and run

root.bind("<Control-s>", lambda event: save())
root.bind("<Control-o>", lambda event: openfile())
root.bind("<Control-Shift-S>", lambda event: saveas())
root.bind("<Control-n>", lambda event: new())

menu.add_cascade(label="File", menu=file_menu)
menu.add_cascade(label="Edit", menu=edit_menu)

text.pack(
    fill="both",
    expand=True
)

root.config(menu=menu)

root.mainloop()
