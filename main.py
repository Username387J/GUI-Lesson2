from tkinter import *
#tkinter toolkit
from tkinter.ttk import *
root=Tk()
root.title("Menubar Project")

menubar = Menu(root)

file = Menu(menubar,tearoff=0)
menubar.add_cascade(label='File',menu=file)
file.add_command(label='New File',command=None)
file.add_command(label='Open...',command=None)
file.add_command(label='Save',command=None)

file.add_separator()
file.add_command(label='Exit', command=root.destroy)

edit = Menu(menubar,tearoff=0)
menubar.add_cascade(label='Edit',menu=edit)

edit.add_command(label='Undo',command=None)
edit.add_command(label='Redo',command=None)
edit.add_separator()
edit.add_command(label="Copy",command=None)
edit.add_command(label="Paste",command=None)
edit.add_separator()
edit.add_command(label="Cut",command=None)
edit.add_command(label="Find",command=None)

help = Menu(menubar,tearoff=0)
menubar.add_cascade(label='Help',menu=help)

help.add_command(label='Help',command=None)
help.add_command(label='About',command=None)
help.add_command(label='Support',command=None)

view = Menu(menubar,tearoff=0)
menubar.add_cascade(label='View',menu=help)

view.add_command(label='Zoom In',command=None)
view.add_command(label='Zoom Out',command=None)
view.add_command(label='Toolbar',command=None)

root.config(menu=menubar)
root.mainloop()
