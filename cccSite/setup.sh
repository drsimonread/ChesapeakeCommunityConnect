
#!/bin/bash

# Chesapeake Community Connect
# Automated Ubuntu Installation

set -euo pipefail

# Navigate to the directory containing this script
cd "$(dirname "$0")"

echo "Starting CCC installation..."

# Check project files
if [ ! -f "manage.py" ] || [ ! -f "requirements.txt" ]; then
    echo "ERROR: Django project files not found."
    exit 1
fi

# Update Ubuntu
echo "Updating Ubuntu..."
sudo apt-get update

# Install system dependencies
echo "Installing dependencies..."

sudo DEBIAN_FRONTEND=noninteractive apt-get install -y \
    git \
    python3 \
    python3-venv \
    python3-pip \
    libmagic1 \
    libapache2-mod-wsgi-py3

# Create virtual environment if missing
if [ ! -f ".venv/bin/activate" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install Python requirements
echo "Installing Python packages..."

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Apply Django migrations
echo "Applying database migrations..."

python manage.py migrate --noinput

echo "======================================"
echo "CCC INSTALLATION COMPLETE!"
echo "======================================"
echo "Run ./start.sh to launch the website."
