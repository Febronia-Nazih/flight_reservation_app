import tkinter as tk
from tkinter import ttk, messagebox
from database import get_reservation_by_id, update_reservation

class EditReservationPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.current_id = None

        header = ttk.Label(self, text='Edit Reservation', font=(None, 16))
        header.pack(pady=10)

        form = ttk.Frame(self)
        form.pack(padx=20, pady=10)

        labels = ['Name', 'Flight Number', 'Departure', 'Destination', 'Date (YYYY-MM-DD)', 'Seat Number']
        self.entries = {}

        for i, label_text in enumerate(labels):
            lbl = ttk.Label(form, text=label_text)
            lbl.grid(row=i, column=0, sticky='w', pady=6)
            ent = ttk.Entry(form, width=40)
            ent.grid(row=i, column=1, pady=6)
            self.entries[label_text] = ent

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=10)

        update_btn = ttk.Button(btn_frame, text='Update', command=self.update_record)
        back_btn = ttk.Button(btn_frame, text='Back', command=lambda: controller.show_frame('ReservationsPage'))
        update_btn.grid(row=0, column=0, padx=6)
        back_btn.grid(row=0, column=1, padx=6)

    def refresh(self, res_id=None):
        if res_id is None:
            return
        self.current_id = res_id
        row = get_reservation_by_id(res_id)
        if not row:
            messagebox.showerror('Error', 'Reservation not found')
            self.controller.show_frame('ReservationsPage')
            return
        _, name, flight, dep, dest, date, seat = row
        mapping = {
            'Name': name,
            'Flight Number': flight,
            'Departure': dep,
            'Destination': dest,
            'Date (YYYY-MM-DD)': date,
            'Seat Number': seat
        }
        for k, v in mapping.items():
            ent = self.entries[k]
            ent.delete(0, 'end')
            ent.insert(0, v)

    def update_record(self):
        if self.current_id is None:
            messagebox.showerror('Error', 'No reservation selected')
            return
        data = {
            'name': self.entries['Name'].get().strip(),
            'flight_number': self.entries['Flight Number'].get().strip(),
            'departure': self.entries['Departure'].get().strip(),
            'destination': self.entries['Destination'].get().strip(),
            'date': self.entries['Date (YYYY-MM-DD)'].get().strip(),
            'seat_number': self.entries['Seat Number'].get().strip()
        }
        if not all(data.values()):
            messagebox.showwarning('Missing Data', 'Please fill all fields.')
            return
        update_reservation(self.current_id, data)
        messagebox.showinfo('Updated', 'Reservation updated successfully')
        self.controller.show_frame('ReservationsPage')
