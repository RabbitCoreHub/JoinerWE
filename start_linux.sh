#!/bin/bash

# Update package list and install required system packages
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip

# Create and activate virtual environment
echo "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Set proper permissions for the script
chmod +x start_linux.sh

# Create a systemd service file
sudo bash -c 'cat > /etc/systemd/system/roblox-auto-joiner.service' << EOL
[Unit]
Description=Roblox Auto Joiner Service
After=network.target

[Service]
User=$USER
WorkingDirectory=$(pwd)
Environment="PATH=$(pwd)/venv/bin"
ExecStart=$(pwd)/venv/bin/python3 $(pwd)/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOL

# Reload systemd and enable the service
sudo systemctl daemon-reload
sudo systemctl enable roblox-auto-joiner.service

# Start the service
echo "Starting Roblox Auto Joiner service..."
sudo systemctl start roblox-auto-joiner.service

# Show service status
echo "Service status:"
systemctl status roblox-auto-joiner.service

echo "\nRoblox Auto Joiner has been installed and started as a system service."
echo "To check logs: journalctl -u roblox-auto-joiner -f"
echo "To stop: sudo systemctl stop roblox-auto-joiner"
echo "To start: sudo systemctl start roblox-auto-joiner"
echo "To enable on boot: sudo systemctl enable roblox-auto-joiner"
