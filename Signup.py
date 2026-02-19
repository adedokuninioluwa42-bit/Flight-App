from tkinter import *
from PIL import Image, ImageTk
import sqlite3 
import subprocess
from tkinter import messagebox
from tkinter import ttk


top = Tk()
top.geometry("600x500+300+0")
top.title("Sign up Main Page")
top.config(background = "White")
top.resizable(0,0)
image = Image.open("./bg.jpg")
photo = ImageTk.PhotoImage(image)

userRole = [
    "Admin",
    "User",
    "Other"
]

def signup(): 
    subprocess.Popen(["python", "signin.py"]) 

def sign():
    Fullname = ent2.get().strip()
    username = ent3.get().strip()
    userrole = Enter_user.get().strip()
    password = ent5.get().strip()
    remark = text6.get("1.0", "end").strip()

    if Fullname == "" or username == "" or password == "":
        messagebox.showerror("Error", "Fullname, username and password are required")
        return

    try:
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()
        cur.execute(
            "INSERT INTO users (fullname, username, userrole, password, remark) VALUES (?, ?, ?, ?, ?)",
            (Fullname, username, userrole, password, remark),
        )
        con.commit()
        con.close()
        messagebox.showinfo("Success", "Successfully registered")
        top.destroy()
    except sqlite3.IntegrityError:
        messagebox.showinfo("Alert", "Record already exists or username taken!")
    except Exception as e:
        messagebox.showerror("Error", f"Unexpected error: {e}")

        
        
                        
imglb = Label(top, image = photo)
imglb.place(relheight = 1, relwidth = 1)


lb1  = Label(top,text = "Sign up page", font = ("Verdana", 20, "bold"), foreground = "black", background = "white")
lb1.grid(row=0, column=1)

lb2 = Label(top, text = "Full name", font = ("verdana", 10, "bold"), foreground = "black", background = "white")
lb2.grid(row = 2, column = 0)

ent2 = Entry(top, width = 50)
ent2.grid(row = 2, column = 1, pady = 10)

lb3 = Label(top, text = "Username", font= ("verdana", 10,"bold"), foreground = "black", background = "white")
lb3.grid(row = 3, column = 0)

ent3 = Entry(top, width =  50)
ent3.grid(row = 3, column = 1)

lb4 = Label(top, text = "User Role", font = ("verdana", 10, "bold"), fg = "black", bg = "white")
lb4.grid(row = 4, column = 0)

Enter_user = ttk.Combobox(top, width = 47, values = userRole)
Enter_user.grid(row = 4, column = 1)

lb5 = Label(top, text = "Password", font =("verdana", 10, "bold"), foreground = "black", background = "white")
lb5.grid(row = 5, column = 0)

ent5 = Entry(top, width = 50, show = "*")
ent5.grid(row =5, column = 1)

lb6 = Label(top,text = "Remark", font = ("verdana", 10, "bold"), foreground = "black", background = "white")
lb6.grid(row = 6, column = 0)

text6 = Text(top, width = 40, height = 10)
text6.grid(row = 6, column = 1, pady = 10)

button = Button(top, text="Signup now", fg = "white", bg = "blue", width = 20, command = sign)
button.grid(row = 7, column = 1, pady = 10)


top.mainloop()

    # Note: install Pillow if missing: pip install pillow




# first step to create an app is dowload ur extension(pip install pillow) and install on ur terminal


