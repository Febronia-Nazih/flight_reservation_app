import tkinter as tk
from tkinter import ttk

class HomePage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        title = ttk.Label(self, text="Flight Reservation System", font=(None, 20))
        title.pack(pady=20)

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=40)

        book_btn = ttk.Button(btn_frame, text="Book Flight", command=lambda: controller.show_frame('BookingPage'))
        view_btn = ttk.Button(btn_frame, text="View Reservations", command=lambda: controller.show_frame('ReservationsPage'))

        book_btn.grid(row=0, column=0, padx=20, ipadx=10, ipady=10)
        view_btn.grid(row=0, column=1, padx=20, ipadx=10, ipady=10)

        footer = ttk.Label(self, text="Built with Tkinter + SQLite")
        footer.pack(side='bottom', pady=10)
