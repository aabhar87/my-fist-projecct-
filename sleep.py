
# import some libraries and modules

from tkinter import Tk, Label
import time

root = Tk()
root.title("need to sleep")
root.configure(background="black")

clock = Label(
    root,
    font=("Arial", 40),
    background="black",
    foreground="purple"
)
clock.pack(padx=20, pady=20)


def currenttime():
    # Find the current time and display it on the clock.
    # Update the time every 1000 milliseconds.
    clock.config(text=time.strftime("%H:%M:%S %p\n%d/%m/%Y"))
    root.after(1000, currenttime)


label = Label(
    root,
    font=("Share Tech Mono", 60, "bold"),
    background="black",
    foreground="purple"
)

label.pack(anchor="center")

currenttime()
root.mainloop()
