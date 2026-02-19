import tkinter as tk
import subprocess
from PIL import Image, ImageTk
import sqlite3
from tkinter import messagebox as msg
from tkinter import ttk

# Drop down

userRole = ["Admin", "User", "Other"]


def frontOffice():
    subprocess.Popen(["python", "office.py"])


def main():
    subprocess.Popen(["python", "admin.py"])


def login():
    username = ent2.get().strip()
    password = ent3.get().strip()
    # selected role from combobox (optional validation)
    selected_role = Enter_user.get().strip()

    if username == "" or password == "" or selected_role == "":
        msg.showinfo("Alert", "Empty record is not allowed!")
        return

    con = sqlite3.connect("Airline.db")
    cur = con.cursor()
    cur.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    result = cur.fetchone()
    con.close()

    if result:
        # result columns: id, fullname, username, userrole, password, remark
        role = result[3] if len(result) > 3 else "user"
        msg.showinfo("Alert", "Login Successful")
        master.destroy()
        if role.lower() == "admin":
            main()
        else:
            frontOffice()
    else:
        msg.showwarning("Warning", "Unauthorized Access!")


master = tk.Tk()

master.geometry("490x300+300+0")
master.title("Sign in main page")
# master.resizable(0,0)
image = Image.open("./bg.jpg")
photo = ImageTk.PhotoImage(image)


imglb = tk.Label(master, image=photo)
imglb.place(relheight=1, relwidth=1)

Lb1 = tk.Label(master, text="Sign in", font=("verdana", 20, "bold"), fg="black")

Lb1.place(x=180, y=0)

Lb2 = tk.Label(master, text="Username", font=("verdana", 10, "bold"), fg="black")
Lb2.place(x=0, y=60)

ent2 = tk.Entry(master, width=50)
ent2.place(x=80, y=60)

Lb3 = tk.Label(master, text="Password", font=("verdana", 10, "bold"), fg="black")
Lb3.place(x=0, y=100)

# eye_btn = tk.Button(master, text = "show", command = toggle_password, width = 5)
# eye_btn.place(x = 80, y = 100)

ent3 = tk.Entry(master, width=50, show="*")
ent3.place(x=80, y=100)

# password_hidden = True

# def toggle_password():
#     global password_hidden
#     if password_hidden:
#         ent3.configure(show = "")
        
#         # eye_btn.configure(text = "Hide") 
#         password_hidden = False 
#     else:
#         ent3.configure(show = "*")
        
#         password_hidden = True

Lb4 = tk.Label(master, text="UserRole", font=("verdana", 10, "bold"), fg="black")
Lb4.place(x=0, y=140)
Enter_user = ttk.Combobox(width=40, values=userRole)
Enter_user.place(x=80, y=140)

btn = tk.Button(master, text="Sign in", fg="black", bg="white", width=20, command=login)
btn.place(x=80, y=180)


master.mainloop()
