from tkinter import *
from PIL import Image, ImageTk, ImageDraw

window = Tk()

window.title("Photo Editor")
window.minsize(600, 700)
window.config(padx=20, pady=20)

baground = None

my_label = Label(text="Photo Editor", fg="black", font=("Arial", 25))
my_label.grid(row=0, column=1)

watermark_text = Entry(width=30, font=("Arial", 10))
watermark_text.insert(END, "Enter the text")
watermark_text.grid(row=2,column=0)

watermark_color = Entry(width=30, font=("Arial", 10))
watermark_color.insert(END, "Enter the text Color")
watermark_color.grid(row=2,column=2)

def add_image():
    global baground

    baground = Image.open("Image/Post.png")
    logo = Image.open("Image/Logo.png")

    logo = logo.resize((50, 50))
    baground = baground.resize((350, 450))
    baground.paste(logo, (250, 350))

    watermark_text_ = watermark_text.get()
    watermark_color_text = watermark_color.get()

    draw = ImageDraw.Draw(baground)
    draw.text((70, 60), text=watermark_text_, fill=watermark_color_text)

    photo = ImageTk.PhotoImage(baground)
    image_label = Label(window, image=photo)
    image_label.image = photo
    image_label.grid(row=4, column=1)

button1 = Button(text="Add Image", fg="blue", font=("Arial", 10), command=add_image)
button1.grid(row=3,column=1)

def save():
    if baground is not None:
        baground.save("Image/New_Image.png")

button2 = Button(text="Save", fg="blue", font=("Arial", 10), command=save)
button2.grid(row=5,column=1)

window.mainloop()