import tkinter as tk
from tkinter import ttk, messagebox
from database import get_all_reservations

class ReservationsPage(ttk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        header = ttk.Label(self, text='Reservations', font=(None, 16))
        header.pack(pady=10)

        self.tree = ttk.Treeview(self, columns=("id","name","flight","departure","destination","date","seat"), show='headings')
        for col, heading in zip(self.tree['columns'], ['ID','Name','Flight No.','Departure','Destination','Date','Seat']):
            self.tree.heading(col, text=heading)
            self.tree.column(col, width=100)
        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=8)

        refresh_btn = ttk.Button(btn_frame, text='Refresh', command=self.refresh)
        edit_btn = ttk.Button(btn_frame, text='Edit', command=self.edit_selected)
        delete_btn = ttk.Button(btn_frame, text='Delete', command=self.delete_selected)
        back_btn = ttk.Button(btn_frame, text='Back', command=lambda: controller.show_frame('HomePage'))

        refresh_btn.grid(row=0, column=0, padx=6)
        edit_btn.grid(row=0, column=1, padx=6)
        delete_btn.grid(row=0, column=2, padx=6)
        back_btn.grid(row=0, column=3, padx=6)

        self.refresh()

    def refresh(self, **kwargs):
        for row in self.tree.get_children():
            self.tree.delete(row)
        rows = get_all_reservations()
        for r in rows:
            self.tree.insert('', 'end', values=r)

    def get_selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning('No selection', 'Please select a reservation first.')
            return None
        item = self.tree.item(sel[0])
        return item['values'][0]

    def edit_selected(self):
        res_id = self.get_selected_id()
        if res_id:
            self.controller.show_frame('EditReservationPage', res_id=res_id)

    def delete_selected(self):
        res_id = self.get_selected_id()
        if res_id:
            confirm = messagebox.askyesno('Confirm Delete', 'Are you sure you want to delete this reservation?')
            if confirm:
                from database import delete_reservation
                delete_reservation(res_id)
                messagebox.showinfo('Deleted', 'Reservation deleted.')
                self.refresh()
