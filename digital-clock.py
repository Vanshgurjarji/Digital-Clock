import time
from tkinter import *

def update_time():
    current_time=time.strftime("%H:%M:%S")
    current_date=time.strftime("%d:%B:%Y")
    clock_label.config(text=current_time)
    date_label.config(text=current_date)
    clock_label.after(1000,update_time)

root=Tk()

root.title("⏰ Digital Clock")
root.geometry("400x200")
root.config(bg="white")

clock_label=Label(root,font=("Arial",50,"bold"),fg="deep sky blue",bg="white")
clock_label.pack(pady=20)

date_label=Label(root,font=("Helvetica", 20),fg="dark orange",bg="white")
date_label.pack()

update_time()

root.mainloop()