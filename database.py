import os, sys, sqlite3

def get_app_dir() -> str:
    
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    
    return os.path.dirname(os.path.abspath(__file__))

DB_PATH = os.path.join(get_app_dir(), "flights.db")

def connect_db():
    
    return sqlite3.connect(DB_PATH)

def ensure_db():

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            flight_number TEXT NOT NULL,
            departure TEXT NOT NULL,
            destination TEXT NOT NULL,
            date TEXT NOT NULL,
            seat_number TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    ensure_db()
    print("✅ DB ready at:", DB_PATH)
