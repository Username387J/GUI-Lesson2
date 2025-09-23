from tkinter import *
from tkinter.ttk import *
import time

#Tk means to create the output screen
root=Tk()
#width and height of output screen
root.geometry("250x250")

def bar():
    progress['value'] = 20
    root.update_idletasks()
    time.sleep(1)

    progress['value'] = 40
    root.update_idletasks()
    time.sleep(1)
    
    progress['value'] = 60
    root.update_idletasks()
    time.sleep(1)

    progress['value'] = 80
    root.update_idletasks()
    time.sleep(1)

    progress['value'] = 100
    root.update_idletasks()
    time.sleep(1)




progress = Progressbar(root, orient=HORIZONTAL,length=100,mode="determinate")
progress.pack(pady=10)

button = Button(root,text="Start Progress",command=bar)
button.pack(pady=10)







root.mainloop()