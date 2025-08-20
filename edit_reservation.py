import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
import reservations
from database import connect_db


def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE reservations 
        SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
        WHERE id=?
    ''', (name, flight_number, departure, destination, date, seat_number, res_id))
    conn.commit()
    conn.close()

def delete_reservation(res_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM reservations WHERE id=?", (res_id,))
    conn.commit()
    conn.close()

def edit_reservation_page(reservation):
    res_id, name, flight_number, departure, destination, date, seat_number = reservation
    changes_made = False

    window = tk.Tk()
    window.title("✏️ Edit Reservation")
    window.geometry("700x600")
    window.resizable(False, False)
    window.configure(bg='#f0f8ff')

    def return_to_reservations():
        nonlocal changes_made
        if changes_made:
            result = messagebox.askyesno("Unsaved Changes", 
                                        "You have unsaved changes. Are you sure you want to go back? All changes will be lost.")
            if result:
                window.destroy()
                reservations.reservations_page()
        else:
            window.destroy()
            reservations.reservations_page()

    def check_changes():
        return_to_reservations()

    window.protocol("WM_DELETE_WINDOW", return_to_reservations)

    header_frame = tk.Frame(window, bg='#f0f8ff')
    header_frame.pack(fill=tk.X, padx=20, pady=10)

    back_btn = tk.Button(header_frame, text="⬅️ Back", 
                       command=return_to_reservations, font=("Arial", 10),
                       bg='#95a5a6', fg='white', width=10, height=1,
                       relief=tk.RAISED, bd=1, cursor="hand2")
    back_btn.pack(side=tk.LEFT)

    def on_back_enter(e):
        e.widget['background'] = '#7f8c8d'
    def on_back_leave(e):
        e.widget['background'] = '#95a5a6'
    def on_back_click(e):
        e.widget.config(relief=tk.SUNKEN)
    def on_back_release(e):
        e.widget.config(relief=tk.RAISED)

    back_btn.bind("<Enter>", on_back_enter)
    back_btn.bind("<Leave>", on_back_leave)
    back_btn.bind("<ButtonPress>", on_back_click)
    back_btn.bind("<ButtonRelease>", on_back_release)

    main_frame = tk.Frame(window, bg='#f0f8ff')
    main_frame.pack(expand=True, fill=tk.BOTH, padx=50, pady=20)

    title_label = tk.Label(main_frame, text="✏️ Edit Reservation", 
                         font=("Arial", 24, "bold"), bg='#f0f8ff', fg='#2c3e50')
    title_label.pack(pady=20)

    form_frame = tk.Frame(main_frame, bg='#f0f8ff')
    form_frame.pack(pady=20)

    original_values = {
        "name": name,
        "flight_number": flight_number,
        "departure": departure,
        "destination": destination,
        "date": date,
        "seat_number": seat_number
    }

    fields = [
        ("👤 Name", name, "entry_name"),
        ("🔢 Flight Number", flight_number, "entry_flight"),
        ("🛫 Departure", departure, "entry_departure"),
        ("🛬 Destination", destination, "entry_destination"),
        ("📅 Date (DD-MM-YYYY)", date, "entry_date"),
        ("💺 Seat Number", seat_number, "entry_seat")
    ]

    entries = {}
    for i, (label_text, value, entry_name) in enumerate(fields):
        label = tk.Label(form_frame, text=label_text, font=("Arial", 12), 
                        bg='#f0f8ff', fg='#2c3e50', anchor='w')
        label.grid(row=i, column=0, sticky='w', pady=8, padx=10)
        
        entry = tk.Entry(form_frame, width=30, font=("Arial", 11), 
                        relief=tk.GROOVE, bd=2)
        entry.insert(0, value)
        entry.grid(row=i, column=1, pady=8, padx=10)
        
        entries[entry_name] = entry

    entry_name = entries["entry_name"]
    entry_flight = entries["entry_flight"]
    entry_departure = entries["entry_departure"]
    entry_destination = entries["entry_destination"]
    entry_date = entries["entry_date"]
    entry_seat = entries["entry_seat"]

    def track_changes(event=None):
        nonlocal changes_made
        current_values = {
            "name": entry_name.get(),
            "flight_number": entry_flight.get(),
            "departure": entry_departure.get(),
            "destination": entry_destination.get(),
            "date": entry_date.get(),
            "seat_number": entry_seat.get()
        }
        changes_made = current_values != original_values

    for entry in [entry_name, entry_flight, entry_departure, entry_destination, entry_date, entry_seat]:
        entry.bind("<KeyRelease>", track_changes)

    button_frame = tk.Frame(main_frame, bg='#f0f8ff')
    button_frame.pack(pady=20)

    def save_changes():
        nonlocal changes_made
        update_reservation(res_id, entry_name.get(), entry_flight.get(),
                           entry_departure.get(), entry_destination.get(),
                           entry_date.get(), entry_seat.get())
        changes_made = False
        messagebox.showinfo("Success", "✅ Reservation updated successfully.")
        window.destroy()
        reservations.reservations_page()

    save_btn = tk.Button(button_frame, text="💾 Update", 
                       command=save_changes, font=("Arial", 12, "bold"),
                       bg='#3498db', fg='white', width=15, height=1,
                       relief=tk.RAISED, bd=2, cursor="hand2")
    save_btn.pack(side=tk.LEFT, padx=10)

    def delete_record():
        confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this reservation?")
        if confirm:
            delete_reservation(res_id)
            messagebox.showinfo("Success", "🗑️ Reservation deleted successfully.")
            window.destroy()
            reservations.reservations_page()

    delete_btn = tk.Button(button_frame, text="🗑️ Delete", 
                         command=delete_record, font=("Arial", 12, "bold"),
                         bg='#e74c3c', fg='white', width=15, height=1,
                         relief=tk.RAISED, bd=2, cursor="hand2")
    delete_btn.pack(side=tk.LEFT, padx=10)

    def on_enter(e):
        e.widget['background'] = '#2980b9' if e.widget['text'] == "💾 Update" else '#c0392b'
    def on_leave(e):
        e.widget['background'] = '#3498db' if e.widget['text'] == "💾 Update" else '#e74c3c'
    def on_click(e):
        e.widget.config(relief=tk.SUNKEN)
    def on_release(e):
        e.widget.config(relief=tk.RAISED)

    save_btn.bind("<Enter>", on_enter)
    save_btn.bind("<Leave>", on_leave)
    save_btn.bind("<ButtonPress>", on_click)
    save_btn.bind("<ButtonRelease>", on_release)

    delete_btn.bind("<Enter>", on_enter)
    delete_btn.bind("<Leave>", on_leave)
    delete_btn.bind("<ButtonPress>", on_click)
    delete_btn.bind("<ButtonRelease>", on_release)

    footer_label = tk.Label(main_frame, text="✈️ Modify or remove your reservation", 
                           font=("Arial", 12), bg='#f0f8ff', fg='#7f8c8d')
    footer_label.pack(side=tk.BOTTOM, pady=15)

    window.mainloop()