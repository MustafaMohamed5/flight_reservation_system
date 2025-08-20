# Flight Reservation App

# Description

This is a simple desktop flight reservation application for booking and managing (see, edit , delete) reservations using: - Python code for programming , Tkinter for GUI and SQLite for data storage.

# Steps of Instalition

1. Download the latest release (ZIP file) from the [Download from GitHub](https://github.com/MustafaMohamed5/flight_reservation_system.git)
2. Extract the ZIP file.  
3. Open the folder named `Application`
3. Inside the Application folder, you will find:
   - `FlightReservation.exe` → the main application  
   - `flights.db` → the SQLite database file 
4. Double-click `FlightReservation.exe` to launch the app.  
   > ⚠️ Note: Do not remove `flights.db` from the folder, it is required to save the data you entered inside application.

# Run The App

1. When you open the application, the **Home Page** will appear with two options:  
   - **Book Flight**  
   - **View Reservations**  

2. **Book Flight** → Opens the booking page, where you can enter the required data to book a flight. After filling in the form, click **Save Reservation**.  

3. **View Reservations** → Opens the reservations page, where you can:  
   - See all reservations you have entered.  
   - Select one to **Edit/Delete**.  

4. If you choose **Edit/Delete**:  
   - You can update the reservation data and click **Update**.  
   - Or you can delete it by clicking **Delete**.  
   - To cancel changes, click **Back** at the top left.  


# Database

The app uses an SQLite database file named `flights.db`

Reservations are automatically saved and reloaded from this file.

Keep this file in the same folder as the application.

## Author

- Mustafa Mohamed Mustafa