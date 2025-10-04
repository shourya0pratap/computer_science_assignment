#parking.py
this program is intended to demonstrate the basic mechanics of a parking system

Project Name: "Smart Parking System"
By: Shourya Pratap Singh
KRMU2501010030
BTech CSE Section A Semester-1

This Python program simulates a **parking management system** that keeps track of cars entering and exiting a parking lot, using a **text file** (`parking_slots.txt`) to store slot data permanently.

1. Initialization:

   * Defines total parking slots (`total_slots = 10`) and the rate per hour (`₹50`).
   * Loads existing parking data from `parking_slots.txt` (if it exists).

2. Entry Process:
   When the user selects **“Entry”**, the program:
    * Checks for available slots.
    * Prompts the user for the car number and car type.
    * Assigns the first free slot and records the **entry time**.
    * Updates the file with the new data.
    * Displays the assigned slot number.

3. Exit Process:
    When the user selects **“Exit”**, the program:
    * Asks for the slot number.
    * Calculates how long the car was parked (in hours).
    * Computes the total fee based on the parking duration.
    * Displays a formatted **receipt** (slot info, car details, entry/exit time, duration, total fee).
    * Removes the car record from the database and updates the file.

4. Invalid Action Handling:
    * If the user enters something other than “Entry” or “Exit,” it displays an “Invalid action” message.

**Key Features:** 
* Persistent storage using a `.txt` file (no data loss between runs).
* Automatic time recording with Python’s `datetime`.
* Receipt generation for each exit.
* Simple and interactive command-line interface.
