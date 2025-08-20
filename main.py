import database
import home

if __name__ == "__main__":
    database.ensure_db()
    home.main()
