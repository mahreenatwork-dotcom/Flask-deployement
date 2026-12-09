#!/bin/bash

echo "Updating repository..."
git pull

echo "Activating virtual environment..."
source .venv/bin/activate

echo "Installing requirements..."
pip install -r requirements.txt

echo "Starting Flask app..."
nohup python3 flask_app.py > flask.log 2>&1 &

echo "Deployment completed!"
