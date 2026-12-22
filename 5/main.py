from tkinter import *
import datetime as dt

window = Tk()
window.title("Typing Speed Test")
window.geometry("650x600")
window.configure(background="#80dfff")

para = "Electric vehicles are changing the way we travel. They use rechargeable batteries to power electric motors, reducing pollution and noise. Modern EVs combine advanced technology, efficient energy systems, and intelligent software to deliver a smoother and more sustainable driving experience."
# para = "Hi my name is Ravish Kumar Verma"

title = Label(text="Typing Speed Test",
              font=("Times New Roman", 25),
              fg="#003049", bg="#80dfff",)
title.pack()

sample = Label(text=para, font=("Poppins", 15), fg="#003049", bg ="#80dfff", wraplength=500,
              justify="left",
              anchor="w",
              padx=15,
              pady=15)
sample.pack(fill="x", padx=20, pady=20)

all_time = []
wpm = None

def result(res):
    if res <= 25:
        report = "Beginner"
    elif res <= 75 and res >25:
        report = "Medium"
    elif res <= 100 and res >75:
        report = "High"
    elif res > 100:
        report = "Excellent"
    result_label = Label(text=f"Your Word Per Minute is {res:.2f}.\nYou are {report} in typing", fg="#003049", bg="#80dfff", font=("Poppins", 15))
    result_label.pack()

def calculate_result():
    global wpm
    time_taken = all_time[-1] - all_time[1]
    hours = time_taken.seconds // 3600
    minutes = (time_taken.seconds % 3600) // 60
    seconds = time_taken.seconds % 60
    total_minutes = hours*60 + minutes + seconds/60
    wpm = len(para.split()) / total_minutes
    result(wpm)

test_finished = False
def typing(event):
    global test_finished

    if test_finished:
        return

    char = user_input.get("1.0", "end-1c")
    time = dt.datetime.now().strftime("%H:%M:%S")
    time_object = dt.datetime.strptime(time, "%H:%M:%S")
    all_time.append(time_object)
    if char == para:
        test_finished = True
        calculate_result()

user_input = Text(height=12, width=500, bg="#E1F5FE", fg="#003049", font=("Poppins", 15),)
user_input.focus()
user_input.bind("<KeyRelease>", typing)
user_input.pack(padx=20, pady=20)


window.mainloop()