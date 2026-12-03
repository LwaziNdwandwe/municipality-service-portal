#!/usr/bin/env bash
# Provisions the Municipality Service Portal VM.

set -euo pipefail #Script stops at the first error

APP_DIR=/vagrant
VENV_DIR=/home/vagrant/venv

echo ">>> Installing system packages"
apt-get update -y
apt-get install -y python3-pip python3-venv

echo ">>> Creating virtualenv (if missing)"
if [ ! -d "$VENV_DIR" ]; then
  sudo -u vagrant python3 -m venv "$VENV_DIR"
fi

echo ">>> Installing Python dependencies"
sudo -u vagrant "$VENV_DIR/bin/pip" install --upgrade pip
sudo -u vagrant "$VENV_DIR/bin/pip" install -r "$APP_DIR/requirements.txt"

echo ">>> Setting up database (if missing)"
if [ ! -f "$APP_DIR/portal.db" ]; then
  cd "$APP_DIR"
  sudo -u vagrant "$VENV_DIR/bin/python" database.py
  sudo -u vagrant "$VENV_DIR/bin/python" seed.py
fi

echo ">>> Installing systemd service"
cat > /etc/systemd/system/portal.service <<EOF
[Unit]
Description=Municipality Service Portal (Flask)
After=network.target
StartLimitIntervalSec=0

[Service]
User=vagrant
WorkingDirectory=$APP_DIR
ExecStart=$VENV_DIR/bin/flask --app app run --host=0.0.0.0 --port=5050
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

systemctl daemon-reload
systemctl enable portal
systemctl restart portal

echo ">>> Done. App should be on http://127.0.0.1:5050 from the host."