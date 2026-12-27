import tkinter as tk

window = tk.Tk()
window.title("Disappearing Text Writing")
window.minsize(600, 600)
window.config(bg="#191A21")

my_label = tk.Label(text="Disappearing Text Writing")
my_label.config(bg="#191A21", fg="#E6E6E6", font=("Arial", 12, "bold"))
my_label.pack()

count = 5
timer_ = None
label = None

def timer():
    global count, timer_, label

    count -= 1
    if count > 0:
        if label:
            label.destroy()
        label = tk.Label(text=f"Remaining Time: {count}", bg="#191A21", fg="#E6E6E6", font=("Arial", 12, "bold"))
        label.pack()
        timer_ = window.after(1000, timer)
    else:
        text.delete("1.0", tk.END)
        if label:
            label.destroy()
        timer_ = None

def check(event):
    global count, timer_, label
    count = 5
    if timer_:
        window.after_cancel(timer_)

    if label:
        label.destroy()
    label = tk.Label(text=f"Remaining Time: {count}", bg="#191A21", fg="#E6E6E6", font=("Arial", 12, "bold"))
    label.pack()
    timer_ = window.after(1000, timer)


text = tk.Text(height=23, width=50, bg="#E6E6E6", fg="#191A21", font=("Poppins", 15),)
text.focus()
text.bind("<KeyRelease>", check)
text.pack()


window.mainloop()
