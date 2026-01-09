#importall necessary libraries
from tkinter import *
from PIL import Image, ImageTk

#creat a window woth a title bar and sret its geometry as well
root = Tk()
root.title('image')
root.geometry('400x400')

upload = Image.open('image.webp')

#convert image to Tk
image = ImageTk.PhotoImage(upload)

#add image to TK lable
label = Label(root, image=image, height=350,width=300)
label.place(x=50, y=0)
label2 = Label(root, text='this is how  you add image ')
label2.place(x=40,y=360)

#runs application
root.mainloop()