import time

current_floor = 0
min_floor = 0
max_floor = 10

print(f"Lift is currently on Floor {current_floor} (Floors {min_floor} to {max_floor}).")

while True:
    user_input = input("\nEnter destination floor (or 'q' to quit): ").strip().lower()

    if user_input == 'q':
        print("Shutting down the lift. Goodbye!")
        break

    # Check if input is a valid number
    if not user_input.isdigit():
        print("Invalid input. Please enter a valid floor number.")
        continue

    target_floor = int(user_input)

    # Check if floor is within building limits
    if target_floor < min_floor or target_floor > max_floor:
        print(f"Floor out of range! Please choose between {min_floor} and {max_floor}.")
        continue

    if target_floor == current_floor:
        print(f"You are already on Floor {current_floor}.")
        continue

    print("Doors closing...")
    time.sleep(1)

    # Move lift up or down using a while loop
    while current_floor != target_floor:
        if current_floor < target_floor:
            current_floor += 1
            print(f"Going up... Floor {current_floor}")
        else:
            current_floor -= 1
            print(f"Going down... Floor {current_floor}")
        time.sleep(0.5)

    print(f"Arrived at Floor {current_floor}. Doors opening...")
