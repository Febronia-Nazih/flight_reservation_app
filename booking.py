import tkinter as tk
from tkinter import ttk, messagebox
from database import add_reservation

class BookingPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        header = ttk.Label(self, text='Book a Flight', font=(None, 16))
        header.pack(pady=10)

        form = ttk.Frame(self)
        form.pack(pady=10, padx=20)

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

        submit = ttk.Button(btn_frame, text='Submit', command=self.submit)
        back = ttk.Button(btn_frame, text='Back', command=lambda: controller.show_frame('HomePage'))
        submit.grid(row=0, column=0, padx=8)
        back.grid(row=0, column=1, padx=8)

    def submit(self):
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

        add_reservation(data)
        messagebox.showinfo('Success', 'Reservation added successfully!')
        # Clear entries
        for e in self.entries.values():
            e.delete(0, 'end')
        self.controller.show_frame('ReservationsPage')
