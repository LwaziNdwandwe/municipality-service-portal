# Municipality Service Portal

A Flask-based internal IT service portal for municipal employees, and my hands-on **DevOps practice project**.

The app gives staff one place to view their assigned devices and log IT support tickets. Alongside the app, I use this repo to practise DevOps: each new skill I learn (virtualisation, provisioning, CI/CD, containers, cloud) gets applied here, so the repo's history shows that progress.

> **Status:** Active development. The app is a work in progress, and so is the infrastructure around it. See the [DevOps roadmap](#devops-roadmap).

---

## DevOps roadmap

- [x] Version control with Git and GitHub
- [x] Run the app on an Ubuntu Linux VM with **Vagrant** (port forwarding restricted to localhost)
- [x] Document every setup step in a [setup log](docs/setup-log.md)
- [ ] Automated provisioning: `vagrant up` installs and starts the app with no manual steps (Bash)
- [ ] CI with **GitHub Actions**: automated checks on every push
- [ ] Containerise the app with **Docker**
- [ ] CD pipeline: build and deploy automatically
- [ ] Deploy to **AWS**, with infrastructure defined in **Terraform**
- [ ] Monitoring: health-check endpoint and basic alerts

---

## Current features

### Device management
- View the device assigned to the logged-in user
- Device make and model, asset number, serial number and warranty information

### IT support tickets
- Submit a ticket with a problem description and priority
- View submitted tickets with their status and the date and time submitted

## Planned app features
- User authentication and login
- User-specific dashboards
- Technician ticket management and assignment
- Ticket status updates
- Manager notifications when tickets are submitted
- Internal staff phonebook and extension directory
- User and department management

---

## Technologies

| Area | Tools |
|---|---|
| Application | Python, Flask, Jinja2, HTML, CSS |
| Database | SQLite |
| Infrastructure | Vagrant, VirtualBox, Ubuntu 22.04, Bash |
| Version control | Git, GitHub |

---

## How it works

```
Browser (Windows host)
   │  http://127.0.0.1:5050
   ▼
Vagrant port forwarding (localhost only)
   │
   ▼
Ubuntu VM ── Flask application
                ├── Displays user device information
                ├── Retrieves submitted tickets
                └── Receives new ticket submissions
                        │
                        ▼
                  SQLite database (users, devices, tickets)
```

---

## Running the project

### Option 1: On a Vagrant VM (recommended)

Requires [VirtualBox](https://www.virtualbox.org/) and [Vagrant](https://www.vagrantup.com/).

```bash
git clone https://github.com/LwaziNdwandwe/municipality-service-portal.git
cd municipality-service-portal
vagrant up
vagrant ssh
```

Inside the VM:

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip
python3 -m venv ~/venv
source ~/venv/bin/activate
cd /vagrant
pip install -r requirements.txt
python database.py
python seed.py
flask --app app run --host=0.0.0.0 --port=5050
```

Then open **http://127.0.0.1:5050** in your browser.

These manual steps will be replaced by an automated provisioning script (see the roadmap).

### Option 2: Locally on Windows

```powershell
git clone https://github.com/LwaziNdwandwe/municipality-service-portal.git
cd municipality-service-portal
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python database.py
python seed.py
python app.py
```

---

## Project structure

```
municipality-service-portal/
├── app.py               # Flask application
├── database.py          # Creates the database and tables
├── seed.py              # Adds test data
├── check_database.py    # Checks database contents
├── requirements.txt     # Python dependencies
├── Vagrantfile          # Ubuntu VM definition
├── docs/
│   └── setup-log.md     # Step-by-step setup log, including issues and fixes
├── static/css/style.css
└── templates/index.html
```

---

## Author

**Lwazi Ndwandwe**
IT Technician moving into DevOps | Final-year BSc IT

GitHub: [LwaziNdwandwe](https://github.com/LwaziNdwandwe) · LinkedIn: [lwazi-ndwandwe](https://linkedin.com/in/lwazi-ndwandwe-26057b198)
