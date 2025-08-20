import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import os
import edit_reservation
import home
from database import connect_db


def fetch_reservations():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reservations")
    rows = cursor.fetchall()
    conn.close()
    return rows

def reservations_page():
    window = tk.Tk()
    window.title("👁️ View Reservations")
    window.geometry("900x600")
    window.resizable(False, False)
    window.configure(bg='#f0f8ff')

    def return_to_home():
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
    main_frame.pack(expand=True, fill=tk.BOTH, padx=40, pady=20)

    title_label = tk.Label(main_frame, text="👁️ All Reservations", 
                          font=("Arial", 20, "bold"), bg='#f0f8ff', fg='#2c3e50')
    title_label.pack(pady=20)

    tree_frame = tk.Frame(main_frame, bg='#f0f8ff')
    tree_frame.pack(fill=tk.BOTH, expand=True, pady=10)

    columns = ("ID", "Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number")
    tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=12)

    style = ttk.Style()
    style.configure("Treeview.Heading", font=("Arial", 10, "bold"))
    style.configure("Treeview", font=("Arial", 9), rowheight=25)

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=110, anchor=tk.CENTER)

    scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    reservations = fetch_reservations()
    for row in reservations:
        tree.insert("", tk.END, values=row)

    button_frame = tk.Frame(main_frame, bg='#f0f8ff')
    button_frame.pack(pady=20)

    def refresh():
        for row in tree.get_children():
            tree.delete(row)
        new_data = fetch_reservations()
        for row in new_data:
            tree.insert("", tk.END, values=row)

    refresh_btn = tk.Button(button_frame, text="🔄 Refresh", 
                          command=refresh, font=("Arial", 12, "bold"),
                          bg='#3498db', fg='white', width=15, height=1,
                          relief=tk.RAISED, bd=2, cursor="hand2")
    refresh_btn.pack(side=tk.LEFT, padx=10)

    def edit_selected():
        selected_item = tree.selection()
        if not selected_item:
            messagebox.showwarning("No Selection", "Please select a reservation to edit.")
            return
        reservation = tree.item(selected_item)["values"]
        window.destroy()
        edit_reservation.edit_reservation_page(reservation)

    edit_btn = tk.Button(button_frame, text="✏️ Edit / Delete", 
                        command=edit_selected, font=("Arial", 11, "bold"),
                        bg='#2ecc71', fg='white', width=15, height=1,
                        relief=tk.RAISED, bd=2, cursor="hand2")
    edit_btn.pack(side=tk.LEFT, padx=10)

    def on_enter(e):
        e.widget['background'] = '#2980b9' if e.widget['text'] == "🔄 Refresh" else '#27ae60'
    def on_leave(e):
        e.widget['background'] = '#3498db' if e.widget['text'] == "🔄 Refresh" else '#2ecc71'
    def on_click(e):
        e.widget.config(relief=tk.SUNKEN)
    def on_release(e):
        e.widget.config(relief=tk.RAISED)

    refresh_btn.bind("<Enter>", on_enter)
    refresh_btn.bind("<Leave>", on_leave)
    refresh_btn.bind("<ButtonPress>", on_click)
    refresh_btn.bind("<ButtonRelease>", on_release)

    edit_btn.bind("<Enter>", on_enter)
    edit_btn.bind("<Leave>", on_leave)
    edit_btn.bind("<ButtonPress>", on_click)
    edit_btn.bind("<ButtonRelease>", on_release)

    footer_label = tk.Label(main_frame, text="✈️ Manage your flight reservations with ease!", 
                           font=("Arial", 12), bg='#f0f8ff', fg='#7f8c8d')
    footer_label.pack(side=tk.BOTTOM, pady=10)

    window.mainloop()

if __name__ == "__main__":
    reservations_page()