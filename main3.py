from tkinter import *
root=Tk()
root.geometry("250x250")
root.title("Loading Screen")

#Similar engine to choose your birth date kind of a thing
s = Spinbox(root, from_=0, to=100)
#Helps place a widget on the screen
s.pack()
root.mainloop()
