class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
class OffRoadVehicle(Vehicle):
    def __init__(self, make, model, year, four_wheel_drive):
        super().__init__(make, model, year)
        self.four_wheel_drive = four_wheel_drive
class SportsCar(Vehicle):
    def __init__(self, make, model, year, max_speed):
        super().__init__(make, model, year)
        self.max_speed = max_speed

        #create objects
vehicle = Vehicle("Toyota", "Corolla", 2020)

offroad = OffRoadVehicle("Jeep", "Wrangler", 2022, True)

sportscar = SportsCar("Ferrari", "488", 2023, 330)

# Display properties
print("Vehicle:", vehicle.make, vehicle.model, vehicle.year)
print("OffRoad Vehicle:", offroad.make, offroad.model, 
      offroad.year, offroad.four_wheel_drive)
print("Sports Car:", sportscar.make, sportscar.model,
      sportscar.year, sportscar.max_speed)

