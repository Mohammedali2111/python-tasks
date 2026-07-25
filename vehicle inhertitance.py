class vehicle:
    def __init__(self, brand, model):
        self.brand=brand
        self.model=model
    def display_vehicle(self):
        print("brand:", self.brand, "model:", self.model)
class car(vehicle):
    def __init__(self, brand, model, fuel_type, seating_capacity):
        super().__init__(brand, model)
        self.fuel_type=fuel_type
        self.seating_capacity=seating_capacity
    def display_car(self):
        print("Fuel type:", self.fuel_type, "Seating capacity:", self.seating_capacity)
c=car("Innova,", "fortuner,", "diesel,", 8)
c.display_vehicle()
c.display_car()
