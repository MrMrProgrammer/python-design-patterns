from abc import ABC, abstractmethod

# region Vehicle Abstract Class


class Vehicle(ABC):
    @abstractmethod
    def move(self):
        raise NotImplementedError


# endregion

# region Vehicles


class Car(Vehicle):
    def move(self):
        print("car is moving ...")


class Truck(Vehicle):
    def move(self):
        print("truck is moving ...")


class Motorcycle(Vehicle):
    def move(self):
        print("motorcycle is moving ...")


# endregion

# region Vehicle Abstract Class


class VehicleFactory(ABC):
    @abstractmethod
    def create_vehicle(self) -> Vehicle:
        raise NotImplementedError


# endregion

# region Vehicle Factories


class CarFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return Car()


class TruckFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return Truck()


class MotorcycleFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return Motorcycle()


# endregion

# region Get Vehicle Factory


def get_vehicle_factory(vehicle_type: str) -> "VehicleFactory":
    factories = {
        "car": CarFactory,
        "truck": TruckFactory,
        "motorcycle": MotorcycleFactory
    }

    if vehicle_type in factories:
        return factories[vehicle_type]()

    raise ValueError("Your desired vehicle factory not found")


# endregion

# region Client Code


if __name__ == "__main__":
    Vehicle_factory = get_vehicle_factory("truck")
    vehicle = Vehicle_factory.create_vehicle()
    vehicle.move()


# endregion
