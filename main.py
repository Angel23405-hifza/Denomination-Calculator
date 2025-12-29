from tkinter import *
from tkinter import messageboxlkj
# from  PIL import Image, ImageTk

# Setting up Main Window
root = Tk()
root.title("Denomination Counter")
root.configure(bg= 'light blue')
root.geometry("650x400")


label1 = Label(root,
               text= "Hey User! Welcome to Denomination Counter Application",
               bg= 'light blue',)
label1.place(relx=0.5, y=340, anchor=CENTER)

# Function to display a message box and proceed if OK is clicked
def msg():
    MsgBox = messagebox.showinfo("Alert", " Do you want calculate the denomination count?")
    if MsgBox == 'ok':
        topwin()

# Adding Buttons to the main window
button1 = Button(root,text=""
    