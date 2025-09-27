import sqlite3
from sqlite3 import Connection

DB_NAME = 'flights.db'

def get_connection() -> Connection:
    return sqlite3.connect(DB_NAME)

def initialize_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT NOT NULL
        )
        '''
    )
    conn.commit()
    conn.close()

# CRUD operations
def add_reservation(data: dict):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        '''INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
           VALUES (?, ?, ?, ?, ?, ?)''',
        (data['name'], data['flight_number'], data['departure'], data['destination'], data['date'], data['seat_number'])
    )
    conn.commit()
    conn.close()

def get_all_reservations():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, name, flight_number, departure, destination, date, seat_number FROM reservations')
    rows = cur.fetchall()
    conn.close()
    return rows

def get_reservation_by_id(res_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, name, flight_number, departure, destination, date, seat_number FROM reservations WHERE id=?', (res_id,))
    row = cur.fetchone()
    conn.close()
    return row

def update_reservation(res_id: int, data: dict):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        '''UPDATE reservations SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=? WHERE id=?''',
        (data['name'], data['flight_number'], data['departure'], data['destination'], data['date'], data['seat_number'], res_id)
    )
    conn.commit()
    conn.close()

def delete_reservation(res_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM reservations WHERE id=?', (res_id,))
    conn.commit()
    conn.close()
