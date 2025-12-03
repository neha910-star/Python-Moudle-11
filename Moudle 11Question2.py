class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.speed = 0
        self.kilometers = 0

    def accelerate(self, speed):
        # Sets the driving speed (cannot exceed max speed)
        self.speed = min(speed, self.max_speed)

    def drive(self, hours):
        # distance = speed × time
        self.kilometers += self.speed * hours



class ElectricCar(Car):
    def __init__(self, registration_number, max_speed, battery_capacity):
        super().__init__(registration_number, max_speed)
        self.battery_capacity = battery_capacity



class GasolineCar(Car):
    def __init__(self, registration_number, max_speed, tank_volume):
        super().__init__(registration_number, max_speed)
        self.tank_volume = tank_volume



# MAIN PROGRAM

def main():
    # Create one electric and one gasoline car
    electric = ElectricCar("ABC-15", 180, 52.5)
    gasoline = GasolineCar("ACD-123", 165, 32.3)


    electric.accelerate(120)   # You can choose any speed <= max
    gasoline.accelerate(140)   # Adjusted to not exceed max_speed (165)


    electric.drive(3)
    gasoline.drive(3)


    print("Electric Car Kilometers:", electric.kilometers)
    print("Gasoline Car Kilometers:", gasoline.kilometers)


main()
