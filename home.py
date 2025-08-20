import tkinter as tk
from tkinter import messagebox
import booking
import reservations

def open_booking():
    root.destroy()
    booking.booking_page()

def open_reservations():
    root.destroy() 
    reservations.reservations_page()

def on_enter(e):
    e.widget['background'] = '#2980b9' if e.widget['text'] == "✈️ Book Flight" else '#27ae60'

def on_leave(e):
    e.widget['background'] = '#3498db' if e.widget['text'] == "✈️ Book Flight" else '#2ecc71'

def on_click(e):
    e.widget.config(relief=tk.SUNKEN)

def on_release(e):
    e.widget.config(relief=tk.RAISED)

def main():
    global root
    root = tk.Tk()
    root.title("Flight Reservation App - Home")
    root.geometry("900x600")
    root.resizable(False, False)
    root.configure(bg='#f0f8ff')

    main_frame = tk.Frame(root, bg='#f0f8ff')
    main_frame.pack(expand=True, fill=tk.BOTH, padx=80, pady=80)

    title_label = tk.Label(main_frame, text="✈️ Flight Reservation System", 
                         font=("Arial", 28, "bold"), bg='#f0f8ff', fg='#2c3e50')
    title_label.pack(pady=30)

    welcome_label = tk.Label(main_frame, text="Welcome to our flight booking system - Your journey begins here!", 
                           font=("Arial", 14), bg='#f0f8ff', fg='#7f8c8d')
    welcome_label.pack(pady=10)

    button_frame = tk.Frame(main_frame, bg='#f0f8ff')
    button_frame.pack(pady=60)

    book_btn = tk.Button(button_frame, text="✈️ Book Flight", width=25, height=3, 
                        command=open_booking, font=("Arial", 14, "bold"),
                        bg='#3498db', fg='white', relief=tk.RAISED, bd=4,
                        cursor="hand2")
    book_btn.pack(side=tk.LEFT, padx=40)
    
    reservations_btn = tk.Button(button_frame, text="👁️ View Reservations", width=25, height=3, 
                               command=open_reservations, font=("Arial", 14, "bold"),
                               bg='#2ecc71', fg='white', relief=tk.RAISED, bd=4,
                               cursor="hand2")
    reservations_btn.pack(side=tk.LEFT, padx=40)
    
    book_btn.bind("<Enter>", on_enter)
    book_btn.bind("<Leave>", on_leave)
    book_btn.bind("<ButtonPress>", on_click)
    book_btn.bind("<ButtonRelease>", on_release)
    
    reservations_btn.bind("<Enter>", on_enter)
    reservations_btn.bind("<Leave>", on_leave)
    reservations_btn.bind("<ButtonPress>", on_click)
    reservations_btn.bind("<ButtonRelease>", on_release)
    
    footer_label = tk.Label(main_frame, text="✈️ Safe travels with us! ✈️", 
                           font=("Arial", 14), bg='#f0f8ff', fg='#7f8c8d')
    footer_label.pack(side=tk.BOTTOM, pady=30)

    root.mainloop()

if __name__ == "__main__":
    main()