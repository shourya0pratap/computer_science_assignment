import datetime as dt

file_name = "parking_slots.txt"     # File to store parking slot data
total_slots = 10                    # Total parking slots
rate_per_hour = 50                  # Parking rate per hour

# Load parking slots from file
parking_slots = {}
try:
    with open(file_name, "r") as f:
        for line in f:
            slot_no, car_no, car_type, entry_time = line.strip().split(",")
            parking_slots[slot_no] = {
                "car_no": car_no,
                "car_type": car_type,
                "entry_time": dt.datetime.fromisoformat(entry_time)
            }
except FileNotFoundError:
    pass  # File will be created when first saving

# Get current time
def current_time():
    return dt.datetime.now()

# Update parking slots to file
def update_database():
    with open(file_name, "w") as f:
        for slot_no, info in parking_slots.items():
            f.write(f"{slot_no},{info['car_no']},{info['car_type']},{info['entry_time'].isoformat()}\n")

# Check if a slot is available
def available_slot_exists():
    if len(parking_slots) < total_slots:
        return True
    return False

# Assign the first available slot
def assign_slot():
    for i in range(1, total_slots + 1):
        if str(i) not in parking_slots:
            return str(i)
    return None

# Calculate parking duration in hours
def calc_duration(entry_time , exit_time):
    seconds = (exit_time - entry_time).total_seconds()
    hours = seconds // 3600
    return int(hours)

# Calculate parking fee
def calc_fee(duration):
    return duration * rate_per_hour

# Display parking receipt
def display_receipt(slot_no , fee , duration):
    info = parking_slots[slot_no]
    print(f"""
\t\tReceipt\n--------------------------------------\n
Slot number:\t\t {slot_no}
Car number:\t\t {info['car_no']}
Car type:\t\t {info['car_type']}
Entry time:\t\t {info['entry_time']}
Exit time:\t\t {dt.datetime.now()}
Duration:\t\t {duration} hours
Total fee:\t\t ₹{fee}                           
""")

# Prompt the user for action (Entry/Exit)
action = input("Enter action (Entry/Exit): ").strip().lower()
if action == "entry":
    if available_slot_exists(): # Check for an available slot
        slot_no = assign_slot() # Get an available slot number
        entry_time = current_time()
        # Prompt the user for car_no and car_type
        parking_slots[slot_no] = {
            "car_no": input("Enter car number: ").strip(),
            "car_type": input("Enter car type: ").strip(),
            "entry_time": entry_time
        }
        # Update the parking slots database
        update_database()
        # Display "Slot assigned" , slot number
        print("Slot assigned:", slot_no)
    else:
        # Display "No slots available"
        print("No slots available")
        
elif action == "exit":
    # Prompt the user for slot number
    slot_no = input("Enter slot number: ").strip()
    if slot_no in parking_slots:
        # Calculate fee and display receipt
        entry_time = parking_slots[slot_no]["entry_time"]
        duration = calc_duration(entry_time, current_time())
        fee = calc_fee(duration)
        display_receipt(slot_no , fee , duration)
        del parking_slots[slot_no]
        update_database()
    else:
        print("Invalid slot number")
else:
   print("Invalid action")
