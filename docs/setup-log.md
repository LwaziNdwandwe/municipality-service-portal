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


## 4. Automating provisioning

### The problem
After shutting down the VM and running `vagrant up` again the app at http://127.0.0.1:5050 wouldn't load.

```bash
curl -v http://localhost:5050
```
- `vagrant up` showed "Machine already provisioned" and my Vagrantfile had no provisioner, so nothing started the app.
- `python3 -m flask` gave `No module named flask`. Flask was installed in `~/venv` but I hadn't activated it so the system Python couldn't find it.

**Cause:** When i ran the application the first time everything was manual. A VM restart stops every running program and nothing restarted the app. Every boot meant SSH in, activate the venv and start Flask by hand.

### The fix
```bash
#!/usr/bin/env bash
```
- Created `provision.sh` in the project root. The first line (shebang) tells Linux to run the script with Bash. 
- The script does the steps in number 3 automatically:
  - installs `python3-pip` and `python3-venv`
  - creates the venv in `/home/vagrant/venv` 
  - installs `requirements.txt`
  - creates and seeds the database if it doesn't exist
  - creates a systemd service (`portal.service`) that starts the app on boot and restarts it if it crashes


```ruby
config.vm.provision "shell", path: "provision.sh"
```
- Tells Vagrant to run the script when the VM is created.

```
*.sh text eol=lf
```
- Added `.gitattributes` so Git always saves `.sh` files with Linux line endings. Windows CRLF line endings break Bash scripts.

```bash
vagrant validate
vagrant destroy -f
vagrant up
```
- Checking the Vagrantfile for errors, deleting the old VM and building a fresh one to test the provisioning from scratch.

### Issues and fixes
| Issue | Cause | Fix |
|---|---|---|
| `vagrant up` timed out and `vagrant ssh` printed nothing | The `ubuntu/jammy64` box hangs during boot on Windows because of its serial port. Found it in the VirtualBox console (frozen at `enp0s3: renamed from eth0`) and in `vagrant ssh --debug` (SSH exit status 255) | Pointed the serial port at nothing and raised the boot timeout |

```ruby
config.vm.boot_timeout = 600

config.vm.provider "virtualbox" do |vb|
  vb.customize ["modifyvm", :id, "--uartmode1", "file", File::NULL]
end
```
- `boot_timeout` gives the VM 10 minutes to boot instead of 5.
- `--uartmode1 file File::NULL` sends the serial port output to nowhere so it can't block the boot.

### Result
```bash
curl -I http://127.0.0.1:5050
```
- Returned `HTTP/1.1 200 OK` from a brand-new VM with no manual steps.
- Ran `vagrant reload` (a reboot) and the app came back by itself.

**Why provisioning:** the setup is now code in the repo, not steps I have to remember. Anyone can clone the project, run `vagrant up` and have a working app. 