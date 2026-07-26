import sqlite3
from datetime import datetime

connection = sqlite3.connect("portal.db")
cursor = connection.cursor()

cursor.execute("""
            INSERT INTO users(
                name,
                surname,
                email,
                password,
                department)
                VALUES(?, ?, ?, ?, ?)""",( #Placeholders for data being inserted to table.
                    "Lwazi",
                    "Ndwandwe",
                    "lwazi.ndwandwe@outlook.com",
                    "Lwazi@123",
                    "Corporate Services"
                ))

user_id = cursor.lastrowid

cursor.execute("""
INSERT INTO devices(
               user_id,
               asset_number,
               make,
               model,
               serial_number,
               warranty)
               VALUES (?, ?, ?, ?, ?, ?)""",(
                   user_id, 
                   9380264,
                   "Lenovo",
                   "Thinkpad L14",
                   "34LKD3321",
                   "2025-06-18"
               ))

cursor.execute("""
            INSERT INTO tickets(
            user_id,
            title,
            description,
            priority,
            created_at
            )
            VALUES(?, ?, ?, ?, ?)""",
            (user_id,
            "Laptop power issues",
            "The Laptop keeps on switching itself off without my consent.",
            "Normal",
            datetime.now().isoformat()
            ))

connection.commit()
connection.close()
