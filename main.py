import tkinter as tk
from tkinter import ttk, messagebox
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage
from database import initialize_db

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation App")
        self.geometry("800x500")
        self.resizable(False, False)

        # initialize DB
        initialize_db()

        container = ttk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (HomePage, BookingPage, ReservationsPage, EditReservationPage):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("HomePage")

    def show_frame(self, page_name, **kwargs):
        frame = self.frames[page_name]
        if hasattr(frame, 'refresh'):
            frame.refresh(**kwargs)
        frame.tkraise()

if __name__ == '__main__':
    app = App()
    app.mainloop()
