
from tkinter import *
from PIL import Image, ImageTk
import speech_to_text
import action

root = Tk()
root.title("AI Assistant")
root.geometry("600x700")
root.resizable(False, False)
root.config(bg="#6F8FAF")

# --- Functions ---
def ask():
    ask_val = speech_to_text.speech_to_text()  # Get user voice input
    if ask_val:
        text.insert(END, "User ---> " + ask_val + "\n")
        bot_val = action.Action(ask_val)
        if bot_val:
            text.insert(END, "BOT <--- " + str(bot_val) + "\n")
        if bot_val == "okay":
            root.destroy()

def send():
    send_val = entry.get()
    if send_val.strip() == "":
        return
    text.insert(END, "User ---> " + send_val + "\n")
    bot_val = action.Action(send_val)
    if bot_val:
        text.insert(END, "BOT <--- " + str(bot_val) + "\n")
    if bot_val == "okay":
        root.destroy()

def del_text():
    text.delete("1.0", END)

# --- UI Setup ---
frame = LabelFrame(root, padx=80, pady=7, borderwidth=3, relief="raised", bg="#6F8FAF")
frame.grid(row=0, column=1, padx=55, pady=10)

text_label = Label(frame, text="AI Assistant", font=("Times New Roman", 14, "bold"), fg="#A3D0FC", bg="#6F8FAF")
text_label.grid(row=0, column=0, padx=20, pady=10)

image = ImageTk.PhotoImage(Image.open("AI Assistant 1.jpg"))
image_label = Label(frame, image=image)
image_label.grid(row=1, column=0, padx=20, pady=10)

text = Text(root, font=('courier', 10, 'bold'), bg="#356696")
text.place(x=100, y=375, width=375, height=110)

entry = Entry(root, justify=CENTER)
entry.place(x=100, y=500, width=350, height=30)

Button(root, text="ASK", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=ask).place(x=70, y=575)
Button(root, text="Send", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=send).place(x=400, y=575)
Button(root, text="Delete", bg="#356696", pady=16, padx=40, borderwidth=3, relief=SOLID, command=del_text).place(x=225, y=575)

root.mainloop()
