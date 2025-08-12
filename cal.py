from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Counter")
root.configure(bg='light blue')
root.geometry('650x400')

img = Image.open("img.jpg")
img = img.resize((300, 300))
photo = ImageTk.PhotoImage(img)

img_label = Label(root, image=photo, bg='light blue')
img_label.place(x=180, y=20)

welcome_label = Label(
    root,
    text="Hey User! Welcome to Denomination Counter Application.",
    bg='light blue',
    font=('Arial', 12)
)
welcome_label.place(relx=0.5, y=340, anchor=CENTER)

def open_top_window():
    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg='light grey')
    top.geometry('500x500')
    
    label = Label(top, text="Enter Amount", font=("Arial", 12), bg='light grey')
    entry = Entry(top, font=("Arial", 12))
    lbl = Label(top, text="Breakdown Of Notes", font=("Arial", 12, "bold"), bg='light grey')

    l1 = Label(top, text="₹2000 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    l2 = Label(top, text="₹1000 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    l3 = Label(top, text="₹500 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    l4 = Label(top, text="₹100 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    l5 = Label(top, text="₹50 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    l6 = Label(top, text="₹20 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    l7 = Label(top, text="₹1 Notes: ", font=("Arial", 12, "bold"), bg='light grey')
    
    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    t4 = Entry(top)
    t5 = Entry(top)
    t6 = Entry(top)
    t7 = Entry(top)

    def calculator():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000
            amount %= 2000

            note500 = amount // 500
            amount %= 500

            note100 = amount // 100
            amount %= 100

            note50 = amount // 50
            amount %= 50

            note20 = amount // 20
            amount %= 20

            note10 = amount // 10
            amount %= 10

            note5 = amount // 5
            amount %= 5

            for t, val in zip([t1, t2, t3, t4, t5, t6, t7],
                              [note2000, note500, note100, note50, note20, note10, note5]):
                t.delete(0, END)
                t.insert(END, str(val))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

    btn = Button(top, text='Calculate', command=calculator, bg='brown', fg='white', font=('Arial', 10, 'bold'))

    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lbl.place(x=140, y=170)

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)
    l4.place(x=180, y=290)
    l5.place(x=180, y=320)
    l6.place(x=180, y=350)
    l7.place(x=180, y=380)

    t1.place(x=270, y=200)
    t2.place(x=270, y=230)
    t3.place(x=270, y=260)
    t4.place(x=270, y=290)
    t5.place(x=270, y=320)
    t6.place(x=270, y=350)
    t7.place(x=270, y=380)

def show_message(): 
    response = messagebox.showinfo("Alert", "Do you want to calculate the denomination count?")
    if response == 'ok': 
        open_top_window()

start_button = Button(
    root,
    text="Let's get started!",
    command=show_message,
    bg='brown',
    fg='white',
    font=('Arial', 11, 'bold')
)
start_button.place(x=260, y=360)

root.mainloop()
