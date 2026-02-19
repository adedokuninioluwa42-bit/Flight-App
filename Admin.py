import tkinter as tk
from PIL import Image,ImageTk
import tkinter.messagebox as message
import sqlite3
import Databaseconnect
from tkinter import ttk, END

master = tk.Tk()
master.geometry("1000x1000+300+0")
master.title("Admin Dashboard")
master.config(background = "#141444")

def fetch_data():
    con = sqlite3.connect("Airline.db")
    cur = con.cursor()
    cur.execute("""select * from flights""")
    rows = cur.fetchall()
    return rows

def display_data():
    for row in fetch_data():
        tree.insert("", END, value = row)

# # CRUD 
# Create
# Read
# update
# Delete

def Add():
    Flight_number = Ent2.get()
    origin = Ent3.get()
    departure_time = Ent4.get()
    arrival_time = Ent5.get()
    destination = Ent6.get()
    
    if Flight_number =="" or origin =="" or departure_time =="" or arrival_time =="" or destination =="":
        message.showinfo("prompt", "Empty Record is not allowed dummy, please fill the form")
    elif Flight_number and origin and departure_time and arrival_time and destination:
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()
        cur.execute("""insert into flights (flight_number, origin, departure_time, arrival_time, destination) values (?,?,?,?,?)""", (Flight_number, origin, departure_time, arrival_time, destination))
        message.showinfo("Alert", "Record sent successfully to flight table")
        con.commit()
        con.close()
        
        Ent2.delete(0, tk.END)
        Ent3.delete(0, tk.END)
        Ent4.delete(0, tk.END)
        Ent5.delete(0, tk.END)
        Ent6.delete(0, tk.END)    
        
        
def Search():
    flight_no = Ent2.get()
    if flight_no:
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()
        cur.execute("""
select flight_number, origin, departure_time, arrival_time, destination from flights where flight_number = ?                    
                    """, (flight_no, ))
        result = cur.fetchone()
        con.close()
        if result: 
            Ent3.insert(0, result[1])
            Ent4.insert(0, result[2])
            Ent5.insert(0, result[3])
            Ent6.insert(0, result[4])
        else:
            message.showinfo("prompt", "Record does not esist in Flight table")
            Ent2.delete(0, tk.END)
            Ent3.delete(0, tk.END)
            Ent4.delete(0, tk.END)
            Ent5.delete(0, tk.END)
            Ent6.delete(0, tk.END)    
        
# def update():
#     flight_number = Ent2.get()
#     origin = Ent3.get()
#     departure_time = Ent4.get()
#     arrival_time = Ent5.get()
#     destination = Ent6.get()
    
#     if flight_number and origin and arrival_time and departure_time and destination:
#         con = sqlite3.connect("Airline.db")
#         cur = con.cursor()
#         cur.execute("""
                    
                    
                    
#                     """)
    

def update():
    flight_number = Ent2.get()
    origin = Ent3.get()
    departure_time = Ent4.get()
    arrival_time = Ent5.get()
    destination = Ent6.get()

    if flight_number and origin and arrival_time and departure_time and destination:
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()
        cur.execute('''update flights set
                    origin = ?, departure_time = ?, arrival_time = ?, destination = ? where flight_number = ?
''', (origin, departure_time, arrival_time, destination, flight_number))
        con.commit()
        con.close()  
        if cur.rowcount > 0:
            message.showinfo("alert", "record updated successful")

        else:
            message.showinfo("prompt", "record is not found")

    else:
        message.showinfo("prompt", "please enter a flight number")    

def delete():
    flight_number = Ent2.get()
    if flight_number:
        con = sqlite3.connect("Airline.db")
        cur = con.cursor()
        
        cur.execute("""delete from flights where flight_number=?
                    """, (flight_number,))
        con.commit()
        con.close()
        if cur.rowcount > 0:
            message.showinfo("prompt", "record deleted successful")

        else:
            message.showinfo("prompt", "flight number is not in flights table") 
    else:
        message.showinfo("prompt", "enter a flight number to delete flight")

                        
                    


Lb1 = tk.Label(master, text = "Flight Dashboard", font = ("verdana", 50, "bold"), foreground = "#ffffff", background = "#141444")
Lb1.place(x = 180, y =0)

leftframe = tk.Frame(master, width = 500, height = 1000)
leftframe.place(x = 0, y = 150)

Lb2 = tk.Label(leftframe, text = "Flight Number", fg = "#000000", font = ("verdana", 12, "bold"))
Lb2.place(x = 0, y = 30)    

Ent2 = tk.Entry(leftframe, width =50, bd = 5)
Ent2.place(x = 150, y = 30)

Lb3 = tk.Label(leftframe, text = "Origin", fg = "#000000", font = ("verdana", 12, "bold"))
Lb3.place(x = 0, y = 60)

Ent3 = tk.Entry(leftframe, width = 50, bd = 5)
Ent3.place(x = 150, y = 60)

Lb4 = tk.Label(leftframe, text = "Departure Time", fg = "#000000", font = ("Verdana", 12, "bold"))
Lb4.place(x = 0, y= 90)

Ent4 = tk.Entry(leftframe, width = 50, bd = 5)
Ent4.place(x = 150, y = 90)

Lb5 = tk.Label(leftframe, text = "Arrival Time", fg = "#000000", font = ("Verdana", 12, "bold"))
Lb5.place(x = 0, y = 120)

Ent5 = tk.Entry(leftframe, width = 50, bd = 5)
Ent5.place(x = 150, y = 120)

Lb6 = tk.Label(leftframe, text = "Destination", fg = "#000000", font = ("Verdana", 12, "bold"))
Lb6.place(x = 0, y = 150)

Ent6 = tk.Entry(leftframe, width = 50, bd = 5)
Ent6.place(x = 150, y = 150)  

button_add = tk.Button(leftframe, text = "Add Flight", fg = "#000", bg = "#fff", command = Add)
button_add.place(x = 150, y = 180)

button_search = tk.Button(leftframe, text = "Search", fg = "#000", bg = "#fff", command = Search)
button_search.place(x = 229, y = 180)

button_update = tk.Button(leftframe, text = "Update Flight", fg = "#000", bg = "#fff", command = update)
button_update.place(x = 290, y = 180)

button_delete = tk.Button(leftframe, text = "Delete Flight", fg = "Red", bg = "#fff", command = delete)
button_delete.place(x = 380, y = 180)

rightframe=tk.Frame(master, width = 500, height = 1000, bg = "#80184c")
rightframe.place(x = 500, y = 150)

labelright = tk.Label(rightframe, text = "Flight booking")
labelright.place(x = 0, y = 0)

cols = ["ID", "Flight_number", "Origin", "Departure time", "Arrival time", "Destination"]
tree = ttk.Treeview(rightframe,column= cols, show = "headings")

for col in cols:
    tree.heading(col, text = col)
    tree.column(col, width = 85)
tree.place(x = 0, y = 50)
    
display_data()

 
master.mainloop()                    
                    



    
    
    
                          
            

    




