import os
import time
import getpass
from datetime import datetime

# 1. OS Intelligence: Retrieving the current system user's name.
user_name = getpass.getuser()

# 2. Time Perception: Fetching the current system time.
current_time = datetime.now()
current_hour = current_time.hour

print("-" * 50)
print("LOGGING INTO THE SYSTEM...")
print("-" * 50)
time.sleep(1.5) # Intentional delay for pacing.

# Addressing the player directly to break the fourth wall.
print(f"\nWelcome to the system, {user_name}.")
time.sleep(2)

# Time-based conditional logic: Checking if it's between midnight and 5 AM.
if 0 <= current_hour <= 5:
    print(f"It's {current_hour} AM... What are you looking for at this hour?")
    time.sleep(2)
else:
    print("Log files are currently encrypted.")
    time.sleep(1)

print("\n[WARNING: 3 INCORRECT ATTEMPTS WILL LOCK THE SYSTEM]")
password = input(f"{user_name}, please enter your access password: ")

# 3. System Response: Handling incorrect input to build tension.
if password == "Agartha123":
    print("\nPassword accepted. Accessing William and Sally's files...")
    # Future game dialogue/logic goes here.
else:
    print("\n[ERROR] Incorrect password.")
    time.sleep(1)
    print("Analyzing system files...")
    time.sleep(2) 
    
    # 4. File System Manipulation: Leaving a physical trace on the user's machine.
    file_name = "SYSTEM_WARNING.txt"
    
    # Creating a text file in the current working directory.
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(f"Stop pushing the system, {user_name}.\n")
        file.write("I am watching your every move.\n")
        file.write(f"I know it is exactly {current_time.strftime('%H:%M:%S')} right now.\n")
        file.write("If you enter the wrong password again, there will be consequences.")
    
    print(f"\n[CRITICAL WARNING] A file has been left in your directory ({file_name}).")
    print("Shutting down the system. Do not run this code again without reading it.")
    time.sleep(2)