import tkinter as tk
from PIL import Image, ImageTk
import tkinter.messagebox as message
import sqlite3
from tkinter import ttk
import random



def Save_passenger():
    name = ent1.get()
    age = ent2.get()
    gender = ent3.get()
    contact = ent4.get()
    passport_number = ent5.get()
    flight_id = ent6.get()
    passenger_id = ent7.get()
    
    if name == "" or age == "" or gender == "" or contact == "" or passport_number == "" or flight_id == "" or passenger_id == "":
        message.info("Alert!", "All fields are Required")
        return
        sqlite3.connect 
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()
        cur.execute('''select count from passenger where passport_number is = ?''', (passport-passport_number, ))
        exits = cur.fetchone()[0]
        if exits :
            message.showerror("ERROR!", "Please passenger with this passport number already exist")
        else:
            cur.execute('''insert into passenger (name, age, gemder, passport_number, contack, passenger_id, flight_id) values(?,?,?,?,?,?,?), (name, age, gender, passport_number, contact, passenger-id, flight_id)''')  
            con.commit()
            message.showinfo("Alert", "Passenger info save successful")
        ent1.delete(0,"end")
        ent2.delete(0,"end")
        ent3.delete(0,"end") 
        ent4.delete(0,"end")   
        ent5.delete(0,"end")
        ent6.delete(0,"end")
        enr7.delete(0,"end")   
        
def safe_flight():
    name = ent1.get()
    age = ent2.get()
    gender = ent3.get()
    contact = ent4.get()
    passport_number =ent5.get()
    flight_id = ent6.get()
    passenger_id = ent7.get()
    
    con = sqlite3.connect("Airline.db")
    cur = con.cursor
    
    
def generate_seat_number():
    seat_number = f"{random.randint (100,9999)}"   
    seat_row = random.choice(["ADB", "BCF", "DFTG", "HFHD", "FGSD","DHGF"]) 
    return seat_number + seat_row
print(generate_seat_number())
    


master = tk.Tk()
master.geometry("500x500+300+0")
master.title("User Dashboard")
master.configure(background = "#ff40b6")
master.resizable(0,0)



lb1 = tk.Label(master, text = "Front Office Account", font = ("vardana", 30, "bold"), background = "#ff40b6", foreground = "black")
lb1.place(x = 10, y = 0)

lb2 = tk.Label(master, text = "Name", font = ("vardana", 12), background = "#ff40b6", foreground = "black")
lb2.place(x = 50, y = 60)

ent1 = tk.Entry(width = 50, relief = "flat")
ent1.place(x = 180, y = 60)

lb3 = tk.Label(master, text = "Age", font = ("vardana", 12), background = "#ff40b6", foreground = "black")
lb3.place(x = 50, y = 90)

ent2 = tk.Spinbox(master, width = 48, from_ = 15, to = 110)
ent2.place(x = 180, y = 90)

lb4 = tk.Label(master, text = "Gender", font = ("vardana", 12), background = "#ff40b6", foreground = "black")
lb4.place(x = 50, y = 120)

ent3 = ttk.Combobox(master, values = ["Male", "Female", "Other"], width = 47)
ent3.place(x = 180, y = 120)

lb5 = tk.Label(master, text = "Contact", font = ("vardana", 12), background = "#ff40b6", foreground = "black")
lb5.place(x = 50, y = 150)

ent4 = tk.Entry(width = 50, relief = "flat")
ent4.place(x = 180, y = 150)

lb6 = tk.Label(master, text = "Passport Number", font = ("vardana", 12), background = "#ff40b6", foreground = "black")
lb6.place(x = 50, y = 180)

ent5 = tk.Entry(width = 50, relief = "flat")
ent5.place(x = 180, y = 180)

lb7 = tk.Label(master, text = "Flight ID", font = ("verdana", 12), fg = "black", bg = "#ff40b6" )
lb7.place(x = 50, y = 210)

ent6 = tk.Entry(master, width = 50, relief = "flat", bd = 1)
ent6.place(x = 180, y = 215)

lb8 = tk.Label(master, text = "Passenger ID", font = ("verdana", 12), fg = "black", bg = "#ff40b6" )
lb8.place(x = 50, y = 245)

ent7 = tk.Entry(master, width = 50, relief = "flat", bd = 1)
ent7.place(x = 180, y = 245)

button_save_flight = tk.Button(master, text = "Save Flight", bg = "#ffffb6", fg = "black", command = Save_passenger)
button_save_flight.place(x = 180, y = 270)

button_book_flight = tk.Button(master, text = "Book Flight", bg = "#ffffb6", fg = "black")
button_book_flight.place(x = 300, y = 270)
master.mainloop()