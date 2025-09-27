# Flight Reservation App (Tkinter + SQLite)

## Overview
A simple desktop app to book, view, edit, and delete flight reservations.

## Features
- Book flights with passenger details
- View reservations in a table
- Edit or delete reservations
- SQLite database auto-created

## Installation
```bash
git clone <repo-url>
cd flight_reservation_app
python main.py
```

## Build EXE (Windows)
```bash
pip install pyinstaller
pyinstaller --onefile --windowed main.py
```

## File Structure
```
flight_reservation_app/
├── main.py
├── database.py
├── home.py
├── booking.py
├── reservations.py
├── edit_reservation.py
├── flights.db
├── requirements.txt
├── README.md
├── .gitignore
```