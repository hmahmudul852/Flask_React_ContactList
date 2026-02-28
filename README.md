# Full-Stack App Contact List

## Overview

This project is a full-stack contact list application built with Flask (backend) and React (frontend). It allows users to add, view, and manage contacts in a modern web interface.

## Features

- Add new contacts
- View all contacts
- Edit and delete contacts
- Responsive UI with React
- RESTful API with Flask

## Project Structure

- `backend/`: Flask API server
  - `main.py`: Main application entry point
  - `models.py`: Database models
  - `config.py`: Configuration settings
  - `requirements.txt`: Python dependencies
- `frontend/`: React client app
  - `src/`: React components and styles
  - `index.html`: Main HTML file
  - `package.json`: Node dependencies

## Setup Instructions

### Backend (Flask)

1. Navigate to the backend folder:
	```bash
	cd backend
	```
2. Create a virtual environment (optional but recommended):
	```bash
	python3 -m venv venv
	source venv/bin/activate
	```
3. Install dependencies:
	```bash
	pip install -r requirements.txt
	```
4. Run the Flask server:
	```bash
	python main.py
	```

### Frontend (React)

1. Navigate to the frontend folder:
	```bash
	cd frontend
	```
2. Install dependencies:
	```bash
	npm install
	```
3. Start the development server:
	```bash
	npm run dev
	```

## Usage

1. Start the backend Flask server (see above).
2. Start the frontend React server (see above).
3. Open your browser and go to `http://localhost:5173` (or the port shown in terminal).
4. Use the app to manage your contacts.

## API Endpoints

- `GET /contacts`: List all contacts
- `POST /contacts`: Add a new contact
- `PUT /contacts/<id>`: Update a contact
- `DELETE /contacts/<id>`: Delete a contact

## License

This project is licensed under the MIT License.

