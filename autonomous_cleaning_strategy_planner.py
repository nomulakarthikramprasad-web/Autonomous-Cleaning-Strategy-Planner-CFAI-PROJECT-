import random
import time


print("Choose Room Size Option")
print("1. Room Size Manual")
print("2. Randomize Room Size")

choice = int(input("Enter your choice (1 or 2): "))

if choice == 1:
    ROWS = int(input("Enter number of rows: "))
    COLS = int(input("Enter number of columns: "))

elif choice == 2:
    ROWS = random.randint(5, 10)
    COLS = random.randint(5, 10)
    print(f"\nRandom Room Size Generated: {ROWS} x {COLS}")

else:
    print("Invalid Choice! Default room size selected.")
    ROWS = 5
    COLS = 5


house = [['0' for _ in range(COLS)] for _ in range(ROWS)]

# Robot Starting Position (Charging Station)
robot_x = 0
robot_y = 0
station = (0, 0)

house[robot_x][robot_y] = 'R'


num_dirt = random.randint(5, 15)

for _ in range(num_dirt):
    x = random.randint(0, ROWS - 1)
    y = random.randint(0, COLS - 1)

    if house[x][y] == '0':
        house[x][y] = 'D'


num_obstacles = random.randint(4, 12)

for _ in range(num_obstacles):
    x = random.randint(0, ROWS - 1)
    y = random.randint(0, COLS - 1)

    if house[x][y] == '0':
        house[x][y] = 'X'


steps = 0
dirt_collected = 0
obstacle_count = 0
visited = set()


battery = 100
max_battery = 100
charging_count = 0


water_per_clean = 0.5
detergent_per_clean = 0.1

total_water_used = 0
total_detergent_used = 0


start_time = time.time()


directions = [
    (0, 1),
    (1, 0),
    (0, -1),
    (-1, 0)
]



def display_house():
    print("\nHouse Status")
    for row in house:
        print(row)
    print()



def battery_required():
    """
    Estimate battery required for next area
    """
    return random.randint(8, 20)



def charge_robot():
    global battery
    global charging_count

    print("\nBattery Low!")
    print("Robot returning to charging station...")

    charging_count += 1
    time.sleep(2)

    battery = 100

    print("Robot Fully Charged!")
    print("Battery Percentage: 100%\n")



def clean_house(start_x, start_y):

    global steps
    global dirt_collected
    global obstacle_count
    global battery
    global total_water_used
    global total_detergent_used

    stack = [(start_x, start_y)]

    while stack:

        x, y = stack.pop()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        
        required_battery = battery_required()

        print("\n--------------------------------")
        print(f"Current Battery: {battery}%")
        print(f"Battery Needed For Next Area: {required_battery}%")

        
        if battery < required_battery:

            print("Not enough battery to clean next area.")

            charge_robot()

        
        battery -= 2
        steps += 1

        print(f"Robot moved to ({x}, {y})")
        print(f"Battery After Area Cleaning: {battery}%")

        
        if house[x][y] == 'D':

            dirt_collected += 1
            house[x][y] = 'C'

            total_water_used += water_per_clean
            total_detergent_used += detergent_per_clean

            battery -= 3

            print(f"Dirt Collected at ({x}, {y})")
            print(f"Water Added: {water_per_clean} Liters")
            print(f"Detergent Added: {detergent_per_clean} Liters")

        
        for dx, dy in directions:

            nx = x + dx
            ny = y + dy

            if 0 <= nx < ROWS and 0 <= ny < COLS:

                if house[nx][ny] == 'X':
                    obstacle_count += 1
                    print(f"Obstacle detected at ({nx}, {ny})")
                    continue

                if (nx, ny) not in visited:
                    stack.append((nx, ny))

    print("\nCleaning Completed Successfully!")



print("\nAutonomous Cleaning Strategy Planner")

command = input("Enter command (Start Cleaning): ")

if command.lower() == "start cleaning":

    print("\nCleaning Started...\n")

    print(f"Room Size: {ROWS} x {COLS}")
    print(f"Initial Battery Percentage: {battery}%")

    display_house()

    clean_house(robot_x, robot_y)

    end_time = time.time()
    total_time = round(end_time - start_time, 2)

    print("\n=========== CLEANING REPORT ===========")
    print("Room Size:", ROWS, "x", COLS)
    print("Total Steps Taken:", steps)
    print("Amount of Dirt Collected:", dirt_collected)
    print("Obstacles Found:", obstacle_count)

    print("\n------ Resource Usage ------")
    print("Total Water Used:", total_water_used, "Liters")
    print("Total Detergent Used:", total_detergent_used, "Liters")

    print("\n------ Battery Analysis ------")
    print("Initial Battery: 100%")
    print("Final Battery:", battery, "%")
    print("Times Recharged:", charging_count)

    print("\n------ Time Analysis ------")
    print("Total Cleaning Time:", total_time, "Seconds")

    display_house()

else:
    print("Invalid Command! Please type 'Start Cleaning'")
