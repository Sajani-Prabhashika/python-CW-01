#Author: Sajani Prabhashika
#Date: 2024/12/10
#Student ID: 20240125

import csv

#first load the csv file so that we can use them later
def load_csv_data(file_path):
    while True:
        try:
            with open(file_path,"r") as file:
                reader = csv.DictReader(file)
                return list(reader)
        except FileNotFoundError:
            print(f"Error: The file '{file_path}' does not exist.")
            break

def is_leap_year(year):
    if year % 4 == 0 and (year % 100 !=0 or year % 400 ==0):
        return True

#Task A: Input Validation
def validate_date_input():
    while True:
        try:
            day = int(input("Please enter the day of the survey in the format dd: "))
            if (1 <= day <= 31):
                break
            else:
                print("Out of range - value must be in the range of 1 and 31")
        except ValueError:
            print("integer required")

    while True:
        try:
            month = int(input("Please enter the month of the survey in the format mm: "))
            if (1 <= month <= 12):
                break
            else:
                print("out of range - the value must be in the range of 1 and 12")
        except ValueError:
            print("integer required")

    while True:
        try:
            year = int(input("Please enter the year of the survey in the format yyyy: "))
            if (2000 <= year <= 2024):
                if month ==2:
                    if day > 29:
                        print("Invalid date for the month of february")
                        break
                    elif day ==29 and not is_leap_year(year):
                        print("Invalid date is february 29 th is available only for the leap year!")
                        break
                elif month in [4, 6, 9, 11] and day > 30:
                    print(f"Invalid date for the month {month} can have maximum of 30 days")
                    break
                break
            else:
                print("out of range - value must be in the range of 2000 and 2024")
        except ValueError:
            print("integer required")

    file_path = f"traffic_data{day:02d}{month:02d}{year}.csv"
    return file_path

#Task B: Outcomes
def process_csv_data(file_path, data):
    print("\t"+f"Choosed file is {file_path}\n")

    total_vehicles = 0
    total_trucks = 0
    total_electric_vehicles = 0
    total_two_wheel_vehicles = 0
    total_buses_Elm_North = 0
    total_vehicles_without_turning = 0
    total_bikes = 0
    total_vehicles_over_speed_limit = 0
    total_vehicles_Elm = 0
    total_vehicles_Hanley = 0
    scooters_Elm = 0
    
    hourly_count = {}
    
    rain_hours = {}   # create an dictionary to input number of hours of rain

    #find total number of vehicles passing through all junctions
    total_vehicles = len(data)

    #total number of trucks passing through all junctions
    for i in data:
        if i["VehicleType"] == "Truck":
            total_trucks+=1

    #total number of electric vehicles passing through all junctions
    for i in data:
        if i["elctricHybrid"] == "True":
            total_electric_vehicles+=1

    #total number of two wheeled vehicles through all junctions(bikes, motorbike, scoorters)
    for i in data:
        if i["VehicleType"] == "Bicycle"or"Motorcycle"or"Scooter":
            total_two_wheel_vehicles+=1

    #total mumber of buses leaving Elm Avenue/Rabbit Road junction heading north
    for i in data:
        if i["VehicleType"] == "Buss" and i['travel_Direction_out'] == 'N':
            total_buses_Elm_North+=1

    #total number of vehicles passing through both junctions without turning left or right
    for i in data:
        if i['travel_Direction_in'] == i['travel_Direction_out']:
            total_vehicles_without_turning+=1

    #percentage of all vehicles recorded that are trucks for the selected date
    percentage_total_trucks = (total_trucks/total_vehicles)*100

    #average number of bicycles per hour for the selected date
    for i in data:
        if i["VehicleType"] == "Bicycle":
            total_bikes+=1
    print(total_bikes)
    average_bicycles_per_hour = total_bikes/24
 
    #Find the total number of vehicles recorded as over the speed limit for the selected date
    for i in data:
        if i['JunctionSpeedLimit'] < i['VehicleSpeed']:
            total_vehicles_over_speed_limit+=1

    #Total number of Vehicles at each junction
    for i in data:
        if i['JunctionName'] == 'Hanley Highway/westway':
            total_vehicles_Hanley+=1

    for i in data:
        if i['JunctionName'] == 'Elm Avenue/Rabbit Road':
            total_vehicles_Elm+=1

    #The total number of hours of rain on the selected day
    for i in data:
        if i.get("Weather_Condition") in ["Heavy Rain", "Light Rain"]:
            hour = i.get("timeOfDay", "").split(":")[0]
            rain_hours[hour]= rain_hours.get(hour, 0) + 1

    if not rain_hours:
        rain_hours_message = "No rain hour records were found"
    else:
        for hour, count in rain_hours.items():
            rain_hours_message = f"for hour {hour} is {count} occurancess were recorded! "

    #The time or times of the peak (busiest) hour on Hanley Highway/westway in the format between 18:00 and 19:00
    for i in data:
        hour = i.get("timeOfDay", "").split(":")[0]  #Extracting the hour from timeofday

        if i.get("JunctionName") == "Hanley Highway/Westway":
            hourly_count[hour] = hourly_count.get(hour, 0) + 1

    if hourly_count:
        peak_hour_Hanley = max(hourly_count, key=hourly_count.get)
        Max_vehicle_count = hourly_count[peak_hour_Hanley]
    else:
        peak_hour_Hanley = None
        Max_vehicle_count = 0

    #Percentage of Scooter at Elm Avenue/Rabbit Road
    for i in data:
        if i['JunctionName'] == 'Elm Avenue/Rabbit Road' and i['VehicleType'] == 'Scooter':
            scooters_Elm+=1
    scooter_percentage = (scooters_Elm/total_vehicles_Elm)*100

    outcomes = {'The total number of vehicles for this date is': total_vehicles,
                'The total number of trucks recorded for this date is': total_trucks,
                'The total number of electric vehicles recorded for this date is': total_electric_vehicles,
                'The total number of two-wheeled vehicles for this date is': total_two_wheel_vehicles,
                'The total number of Buses leaving Elm Avenue/Rabbit Road heading North is': total_buses_Elm_North,
                'The total number of vehicles through both junctions not turning left or right is': total_vehicles_without_turning,
                'The percentage of total vehicles recorded that are trucks for this date is': int(percentage_total_trucks),
                'The average number of Bikes per hour for this date is': int(average_bicycles_per_hour),
                'The total number of vehicles recorded as over the speed limit for this date': total_vehicles_over_speed_limit,
                'The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is': total_vehicles_Elm,
                'The total number of vehicles recorded through Hanley Highway/Westway junction is': total_vehicles_Hanley,
                round(scooter_percentage, 2): '% of vehicles recorded through the Elm Avenue/Rabbit Road are scooters.',
                "Rainy Hours": rain_hours_message,
                'The hour with highest number of vehicles on Hanley/Westway is':f"{peak_hour_Hanley}:00 hour ; with {Max_vehicle_count} vehicles",
                }   #took the busiest hour and the number of vehicles at that hour together as a one outcome
    return outcomes

def display_outcomes(outcomes):
    if outcomes == None:
        print("No outcomes to display, process data first!")
        return
    
    for key,values in outcomes.items(): #to display outcomes in a formatted way
        print(f"{key}: {values}")


#Task c: Save results to a text file
def save_results_to_file(outcomes, file_path, file_name = "results.txt"):
    if not outcomes:
        print("No outcomes to display, process dats first!")
    try:
        with open("result.txt", mode = "a") as file:
            file.write(f"\t*************************Processed outcomes for {file_path}***************************\n\n")
            for key, values in outcomes.items():
                file.write(f"{key}: {values}\n")
            file.write("\n")
        print("outcomes were successfully saved to result.text")
    except Exception as e:
        print(f"Error while saving results:{e}")


#calling the function
outcomes=None
data=None

file_path=validate_date_input()
data = load_csv_data(file_path) 

if data:
    outcomes = process_csv_data(file_path, data)
    display_outcomes(outcomes)

    if outcomes:
        save_results_to_file(outcomes, file_path,file_name="result.txt")
    else:
        print("error")
else:
    print("error")
