import sqlite3

connection = sqlite3.connect("portal.db")

cursor = connection.cursor()

cursor.execute("SELECT * FROM tickets")

tickets = cursor.fetchall()

for ticket in tickets:
    print(ticket)

connection.close()