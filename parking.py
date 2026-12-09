space = 100
car_count = 0
car = 4
truck_count = 0
truck = 10
bike_count = 0
bike = 2

while True:
    print("\nMAIN MENU")
    print("1 - Park a vehicle")
    print("2 - Remove a vehicle")
    print("3 - Check available space")
    print("4 - Exit")
    choice = int(input("Choose a menu option: "))

    if choice == 1:
        print("1 - Car")
        print("2 - Bike")
        print("3 - Truck")
        vehicle = int(input("Choose a vehicle to park: "))

        if vehicle == 1:
            if space >= car:
                space -= car
                car_count += 1
                print("Car parked")
            else:
                print("Not enough space for a car")
        elif vehicle == 2:
            if space >= bike:
                space -= bike
                bike_count += 1
                print("Bike parked")
            else:
                print("Not enough space for a bike")
        elif vehicle == 3:
            if space >= truck:
                space -= truck
                truck_count += 1
                print("Truck parked")
            else:
                print("Not enough space for a truck")
        else:
            print("Invalid vehicle choice")

    elif choice == 2:
        print("1 - Car")
        print("2 - Bike")
        print("3 - Truck")
        vehicle = int(input("Choose a vehicle to remove: "))

        if vehicle == 1:
            if car_count > 0:
                space += car
                car_count -= 1
                print("Car removed")
            else:
                print("No car is parked")
        elif vehicle == 2:
            if bike_count > 0:
                space += bike
                bike_count -= 1
                print("Bike removed")
            else:
                print("No bike is parked")
        elif vehicle == 3:
            if truck_count > 0:
                space += truck
                truck_count -= 1
                print("Truck removed")
            else:
                print("No truck is parked")
        else:
            print("Invalid vehicle choice")

    elif choice == 3:
        print("Available space:", space)
        print("Cars parked:", car_count)
        print("Bikes parked:", bike_count)
        print("Trucks parked:", truck_count)

    elif choice == 4:
        print("Exiting parking system")
        break

    else:
        print("Invalid menu choice")
