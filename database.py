import sqlite3

def create_database():
    connection = sqlite3.connect("portal.db") #database connection, if does not exist, create one "portal.db"

    cursor = connection.cursor() #enables python to send sql commands to database

    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS users( 
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL,
                   surname TEXT NOT NULL,
                   email TEXT NOT NULL UNIQUE,
                   password TEXT NOT NULL,
                   department TEXT NOT NULL,
                   manager_id INTEGER)
                   """)
    
    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS devices(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id INTEGER NOT NULL,
                   asset_number INTEGER NOT NULL UNIQUE,
                   make TEXT NOT NULL,
                   model TEXT NOT NULL,
                   serial_number TEXT NOT NULL UNIQUE,
                   warranty TEXT, 
                   FOREIGN KEY (user_id) REFERENCES users (id))
                   """)
    

    cursor.execute("""
                    CREATE TABLE IF NOT EXISTS tickets(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id INTEGER NOT NULL,
                   title TEXT NOT NULL,
                   description TEXT NOT NULL, 
                   status TEXT NOT NULL DEFAULT 'Submitted',
                   priority TEXT NOT NULL DEFAULT 'Normal',
                   assigned_to INTEGER,
                   created_at TEXT NOT NULL, 
                   updated_at TEXT, 
                   FOREIGN KEY (user_id) REFERENCES users (id))
                   """)
    

    connection.commit() #saves all changes
    connection.close() #closing database connection

if __name__=="__main__":
    create_database()