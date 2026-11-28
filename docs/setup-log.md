# Setup log: municipality service portal on a Vagrant VM

## 1. Cloned the project
```bash
mkdir -p ~/projects && cd ~/projects
```
- Creates a projects folder (`-p` = no error if it already exists).
- && only runs cd if mkdir succeeds.

```bash
git clone https://github.com/LwaziNdwandwe/municipality-service-portal.git 
cd municipality-service-portal
```
- Downloading the repo and moving into the project folder. 

## 2. Creating the VM
```bash
vagrant box list
```
-checking which box is already downloaded.

```bash
vagrant init ubuntu/jammy64
```
- Creating the vagrantfile

```ruby
config.vm.network "forwarded_port", guest: 5050, host: 5050, host_ip: "127.0.0.1"
```
- Forward port 5050 in the vm to port 5050 on windows so the app can open in my browser.
- the host ip means only my computer can reach it and not the whole network.

```bash
echo ".vagrant/" >> .gitignore
```
- Keeping the Vagrant local machine files out of Github

```bash
vagrant up
```
- Creating and booting up the vm and it will share my project folder 

### Issues and fixes
| Issue | Cause | Fix |
| `vagrant up` failed: port 5000 already in use | Another program on Windows was using port 5000 | Changed the port to 5050 |

## 3. Running application manually in the VM
```bash
vagrant ssh
```
- logging into the vm over ssh.

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip
```
- Refreshing the package list then installing Pythons virtual environment and pip tools

```bash
python3 -m venv ~/venv
source ~/venv/bin/activate
```
- creating and activating the virtual environment in the VMs home folder.

```bash
cd /vagrant
pip install -r requirements.txt
python database.py
python seed.py
```
- moving into the shared project folder then installing dependencies, creating the database and adding the test data.

```bash
flask --app app run --host=0.0.0.0 --port=5050
```
- starts the app

**Result** opened https://127.0.0.1:5050 on my windows browswer and the portal loaded 
