from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("✨ Denomination Calculator ✨")
root.configure(bg="#e8d9ff")  
root.geometry("600x400")

try:
    upload = Image.open("a.png")  
    upload = upload.resize((250, 250))
    image = ImageTk.PhotoImage(upload)

    label = Label(root, image=image, bg="#e8d9ff")
    label.place(x=180, y=20)
except:
    label = Label(root, text="(Image Missing)", bg="#e8d9ff",
                  fg="#6a4ea0", font=("Arial", 14))
    label.place(x=220, y=120)

label1 = Label(root,
               text="🌸 Hey user! Welcome to the Denomination App 🌸",
               bg="#e8d9ff",
               fg="#5a2d82",
               font=("Poppins", 12))
label1.place(relx=0.5, y=330, anchor=CENTER)


def msg():
    MsgBox = messagebox.askyesno("Alert", "Do you want to calculate the denomination count?")
    if MsgBox:
        topwin()


button1 = Button(root,
                 text="✨ Let's Get Started! ✨",
                 command=msg,
                 bg="#c79bff",
                 fg="white",
                 activebackground="#b67aff",
                 font=("Poppins", 12, "bold"),
                 relief="flat",
                 width=20,
                 cursor="hand2")
button1.place(x=200, y=360)

def topwin():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="#f6e6ff")  
    top.geometry("600x350+50+50")

    label1 = Label(top, text="Enter Total Amount", bg="#dcbcff",
                   fg="#4a2c6f", font=("Poppins", 12, "bold"))
    label1.place(x=220, y=20)

    entry = Entry(top, width=20, font=("Poppins", 11))
    entry.place(x=220, y=60)

    lbl = Label(top, text="Here is the note count:", bg="#dcbcff",
                fg="#4a2c6f", font=("Poppins", 12))
    lbl.place(x=220, y=110)

    l1 = Label(top, text="₹2000:", bg="#f6e6ff", fg="#4a2c6f", font=("Poppins", 11))
    l2 = Label(top, text="₹500:", bg="#f6e6ff", fg="#4a2c6f", font=("Poppins", 11))
    l3 = Label(top, text="₹100:", bg="#f6e6ff", fg="#4a2c6f", font=("Poppins", 11))

    l1.place(x=180, y=160)
    l2.place(x=180, y=200)
    l3.place(x=180, y=240)

    t1 = Entry(top, width=10, font=("Poppins", 11))
    t2 = Entry(top, width=10, font=("Poppins", 11))
    t3 = Entry(top, width=10, font=("Poppins", 11))

    t1.place(x=270, y=160)
    t2.place(x=270, y=200)
    t3.place(x=270, y=240)

    def calculator():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000
            amount %= 2000

            note500 = amount // 500
            amount %= 500

            note100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")

    btn = Button(top, text="Calculate ✨", command=calculator,
                 bg="#c79bff", fg="white", font=("Poppins", 12, "bold"),
                 relief="flat", width=15, cursor="hand2",
                 activebackground="#b67aff")
    btn.place(x=230, y=290)


root.mainloop()


    