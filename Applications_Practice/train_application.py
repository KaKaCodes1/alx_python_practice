train_number = 0 
departure_time = "" 
fare = 0 
destination = "" 
arrival_time = "" 
departure_day = ""


def capture_train_info():
    print("Capture Train information")
    train_number = int(input("Enter Train Number: "))
    departure_time = input("Enter Departure Time: ")
    fare = float(input("Enter Train Fare: "))
    destination = input("Enter Destination: ")
    arrival_time = input("Enter Arrival Time: ")
    departure_day = input("Enter Departure Day: ")

    train_info = {
        "train_number" : train_number,
        "departure_time" : departure_time,
        "fare" : fare,
        "destination" : destination,
        "arrival_time" : arrival_time,
        "departure_day" : departure_day
    }
    return train_info

def search_train_available(train_info):
    print()
    print("Welcome passenger! Search for your train...")
    search_departure_time = input("Enter Departure Time: ")
    search_destination = input("Enter Destination: ")
    search_departure_day = input("Enter Departure Day: ")

    if search_departure_day == train_info["departure_day"] and search_destination == train_info["destination"] and search_departure_time == train_info["departure_time"]:
        print(f"The train {train_info["train_number"]} is available. The fare is Sh{train_info["fare"]} and it's arrival time is {train_info["arrival_time"]}")
    else:
        print("The train is not available")

train1 = capture_train_info()

search_train_available(train1)
