class Vehicle:
    color = "Білий"

    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

    def set_seating_capacity(self, capacity):
        self.seating_capacity = capacity

    def display_properties(self):
        print(f"Швидкість: {self.max_speed} км/год, Пробіг: {self.mileage} км, Колір: {self.color}")
        if hasattr(self, 'seating_capacity'):
            print(f"Кількість пасажирських місць: {self.seating_capacity}")
        else:
            print("Кількість пасажирських місць: не задано")
        print("-" * 40)

if __name__ == "__main__":
    vehicle1 = Vehicle(200, 50000)
    vehicle1.set_seating_capacity(5)

    vehicle2 = Vehicle(180, 75000)
    vehicle2.set_seating_capacity(4)

    print("Характеристики першого автомобіля:")
    vehicle1.display_properties()

    print("Характеристики другого автомобіля:")
    vehicle2.display_properties()
