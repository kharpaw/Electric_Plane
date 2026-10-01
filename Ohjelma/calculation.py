from database import mysql_connection
connection = mysql_connection()


def calculate_battery_usage(distance):
    return distance / 100 * 2
# 2% the plane will travel 100km 

distance = 200
battery = 100

battery_used = calculate_battery_usage(distance)
current_battery = battery - battery_used

print(f"Battery used: {battery_used:.0f}%")


if battery < battery_used:
    print("Not enough battery!")
else:
    print("You can fly!")
    
print(f"Your current battery: {current_battery:.0f}%")