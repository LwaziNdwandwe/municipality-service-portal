# Municipality Service Portal

A Flask based internal service portal designed to help municipal employees access IT services and manage common IT support needs.

The portal is currently under active development. The long-term goal is to provide employees with a central place to manage IT related services, including support tickets, device information and internal staff services.

## Current Features

### Device Management

* View the device assigned to the logged-in user
* Display device make and model
* Display asset number
* Display serial number
* Display warranty information

### IT Support Tickets

* Submit IT support tickets
* Describe the problem or issue
* Select ticket priority
* View submitted tickets
* View ticket status
* View the date and time a ticket was submitted

## Planned Features

The following features are planned for future development:

* User authentication and login
* User-specific dashboards
* IT technician ticket management
* Ticket assignment to IT technicians
* Ticket status updates
* Manager notifications when tickets are submitted
* Internal staff phonebook and extension directory
* Improved device management
* User and department management

## Technologies Used

* Python
* Flask
* SQLite
* Jinja2
* HTML
* CSS
* Git
* GitHub

## Project Structure

```text
municipality-service-portal/
│
├── app.py
├── database.py
├── seed.py
├── check_database.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── static/
│   └── css/
│       └── style.css
│
└── templates/
    └── index.html
```

## How It Works

The application is built using Flask and uses SQLite as its database.

The main application flow is:

```text
User
  │
  ▼
Flask Application
  │
  ├── Displays user device information
  │
  ├── Retrieves submitted tickets
  │
  └── Receives new ticket submissions
          │
          ▼
       SQLite Database
```

The database contains tables for users, devices, and tickets. Flask communicates with the SQLite database to retrieve and store application data.

## Running the Project

### 1. Clone the Repository

```bash
git clone https://github.com/LwaziNdwandwe/municipality-service-portal.git
```

### 2. Navigate to the Project

```bash
cd municipality-service-portal
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Create the Database

```bash
python database.py
```

### 7. Add Test Data

```bash
python seed.py
```

### 8. Run the Application

```bash
python app.py
```

The application can then be accessed through the local Flask development server.

## Project Status

**Status: Active Development**

This project is being developed as a practical software development project to explore and apply concepts including:

* Web application development
* Flask
* Python
* Database design
* SQL and SQLite
* CRUD operations
* Jinja2 templating
* Git and GitHub
* Software development practices

New features and improvements will be added as development continues.

## Author

**Lwazi Ndwandwe**

IT Technician | Final-Year BSc IT Student | Aspiring Software Developer

GitHub: [LwaziNdwandwe](https://github.com/LwaziNdwandwe)
