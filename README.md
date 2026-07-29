# Inventory API

A simple FastAPI-based Inventory Management API with Products and Categories,
built with JSON file persistence.

## Setup & Run

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs
