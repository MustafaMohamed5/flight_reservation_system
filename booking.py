import tkinter as tk
from tkinter import messagebox
import sqlite3
import os
import home
from database import connect_db



def add_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, flight_number, departure, destination, date, seat_number))
    conn.commit()
    conn.close()

def booking_page():
    def submit_form():
        name = entry_name.get()
        flight_number = entry_flight.get()
        departure = entry_departure.get()
        destination = entry_destination.get()
        date = entry_date.get()
        seat_number = entry_seat.get()

        if not (name and flight_number and departure and destination and date and seat_number):
            messagebox.showerror("Error", "Please fill all fields")
            return

        add_reservation(name, flight_number, departure, destination, date, seat_number)
        messagebox.showinfo("Success", "✅ The reservation has been added successfully!")
        
        entry_name.delete(0, tk.END)
        entry_flight.delete(0, tk.END)
        entry_departure.delete(0, tk.END)
        entry_destination.delete(0, tk.END)
        entry_date.delete(0, tk.END)
        entry_seat.delete(0, tk.END)

    window = tk.Tk()
    window.title("✈️ Flight Booking")
    window.geometry("700x600")
    window.resizable(False, False)
    window.configure(bg='#f0f8ff')

    def return_to_home():

        has_data = any([
            entry_name.get(),
            entry_flight.get(),
            entry_departure.get(),
            entry_destination.get(),
            entry_date.get(),
            entry_seat.get()
        ])
        
        if has_data:
            result = messagebox.askyesno("Unsaved Data", 
                                        "You have entered data that will be lost. Are you sure you want to go back?")
            if result:
                window.destroy()
                home.main()
        else:
            window.destroy()
            home.main()

    header_frame = tk.Frame(window, bg='#f0f8ff')
    header_frame.pack(fill=tk.X, padx=20, pady=10)

    back_btn = tk.Button(header_frame, text="⬅️ Back", 
                       command=return_to_home, font=("Arial", 10),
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

    title_label = tk.Label(main_frame, text="✈️ Book a Flight", 
                         font=("Arial", 24, "bold"), bg='#f0f8ff', fg='#2c3e50')
    title_label.pack(pady=20)

    form_frame = tk.Frame(main_frame, bg='#f0f8ff')
    form_frame.pack(pady=20)

    fields = [
        ("👤 Name", "entry_name"),
        ("🔢 Flight Number", "entry_flight"),
        ("🛫 Departure", "entry_departure"),
        ("🛬 Destination", "entry_destination"),
        ("📅 Date (DD-MM-YYYY)", "entry_date"),
        ("💺 Seat Number", "entry_seat")
    ]

    entries = {}
    for i, (label_text, entry_name) in enumerate(fields):
        label = tk.Label(form_frame, text=label_text, font=("Arial", 12), 
                        bg='#f0f8ff', fg='#2c3e50', anchor='w')
        label.grid(row=i, column=0, sticky='w', pady=8, padx=10)
        
        entry = tk.Entry(form_frame, width=30, font=("Arial", 11), 
                        relief=tk.GROOVE, bd=2)
        entry.grid(row=i, column=1, pady=8, padx=10)
        
        entries[entry_name] = entry

    entry_name = entries["entry_name"]
    entry_flight = entries["entry_flight"]
    entry_departure = entries["entry_departure"]
    entry_destination = entries["entry_destination"]
    entry_date = entries["entry_date"]
    entry_seat = entries["entry_seat"]

    button_frame = tk.Frame(main_frame, bg='#f0f8ff')
    button_frame.pack(pady=20)

    submit_btn = tk.Button(button_frame, text="💾 Save Reservation", 
                         command=submit_form, font=("Arial", 14, "bold"),
                         bg='#3498db', fg='white', width=20, height=2,
                         relief=tk.RAISED, bd=3, cursor="hand2")
    submit_btn.pack(pady=10)

    def on_enter(e):
        e.widget['background'] = '#2980b9'
    def on_leave(e):
        e.widget['background'] = '#3498db'
    def on_click(e):
        e.widget.config(relief=tk.SUNKEN)
    def on_release(e):
        e.widget.config(relief=tk.RAISED)

    submit_btn.bind("<Enter>", on_enter)
    submit_btn.bind("<Leave>", on_leave)
    submit_btn.bind("<ButtonPress>", on_click)
    submit_btn.bind("<ButtonRelease>", on_release)

    footer_label = tk.Label(main_frame, text="✈️ Book your next adventure with us!", 
                           font=("Arial", 12), bg='#f0f8ff', fg='#7f8c8d')
    footer_label.pack(side=tk.BOTTOM, pady=20)

    window.mainloop()

if __name__ == "__main__":
    booking_page()