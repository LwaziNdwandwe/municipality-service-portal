from flask import Flask, render_template, request, redirect #request allows Flask to receive information sent by browser and redirect allows flask to send user to another page.
import sqlite3
from datetime import datetime


app = Flask(__name__)  #giving imported class Flask a variable 

def get_db_connection():
    connection = sqlite3.connect("portal.db")
    connection.row_factory = sqlite3.Row
    return connection


@app.route("/") #decorator, tells Flask to visit users URL and execute this function
def home():
    connection = get_db_connection()

    #finds the first device belonging to userID 1
    #using a placeholder instead of have the actual value in query
    device = connection.execute(
        "SELECT * FROM devices WHERE user_id = ?",
        (1,)
    ).fetchone()

    tickets = connection.execute(
        "SELECT * FROM tickets WHERE user_id = ?",
        (1,)
       
    ).fetchall()

    connection.close()


    return render_template(
        "index.html", 
        device = device,
        tickets = tickets) #Jinjs template renders index.html and makes device available to the page.

@app.route("/submit-ticket", methods=["POST"])
def submit_ticket():
    title = request.form["title"] #Flask retrieving values entered by user
    description = request.form["description"]
    priority = request.form["priority"]

    connection = get_db_connection()

    connection.execute("""
        INSERT INTO tickets(
        user_id,
        title,
        description,
        priority,
        created_at
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (1, title, description, priority, datetime.now().isoformat())
    )

    connection.commit()
    connection.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True, port=5001) #Starts the web server