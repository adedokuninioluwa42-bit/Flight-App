import sqlite3

# databace connection 
con = sqlite3.connect('Airline.db')

# Table creation 
cur = con.cursor()

# Table name 
cur.execute('''create table if not exists users(
    id  INTEGER PRIMARY KEY AUTOINCREMENT,
    FULLNAME VARCHAR(20) UNIQUE NOT NULL,
    USERNAME VARCHAR(20) UNIQUE NOT NULL,
    USEROLE VARCHAR (20) UNIQUE NOT NULL,
    PASSWORD VARCHAR(20) NOT NULL,
    REMARK VARCHAR(50) UNIQUE NOT NULL
)
            
            '''
    
    
)

1

cur.execute(''' create table if not exists flights(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    flight_number varchar(20) unique not null,
    origin varchar(20) unique not null,
    departure_time varchar(20) not null,
    arrival_time varchar(20) not null,
    destination varchar(50) unique not null
)                 
                    
            ''')

cur.execute(""" create table if not exists passengers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name Varchar (20) unique not null,
    age integer not null,
    gender varchar (10) not null,
    passport_number Varchar (20) not null,
    contact Varchar (15) not null
)
                       
            """)


cur.execute(""" create table if not exists bookings(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    passenger_id not null,
    flight_id integer not null,
    foreign key (passenger_id) references passenger(id),
    foreign key (flight_id) references flights(id)
)
            """)






















