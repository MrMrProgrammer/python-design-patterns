from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def move(self):
        raise NotImplementedError


class Car(Vehicle):
    def move(self):
        print("car is moving ...")


class Truck(Vehicle):
    def move(self):
        print("truck is moving ...")


class Motorcycle(Vehicle):
    def move(self):
        print("motorcycle is moving ...")


class VehicleFactory(ABC):
    @abstractmethod
    def create_vehicle(self) -> Vehicle:
        raise NotImplementedError


class CarFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return Car()


class TruckFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return Truck()


class MotorcycleFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return Motorcycle()


def get_vehicle_factory(vehicle_type: str) -> "VehicleFactory":
    factories = {
        "car": CarFactory,
        "truck": TruckFactory,
        "motorcycle": MotorcycleFactory
    }

    if vehicle_type in factories:
        return factories[vehicle_type]()

    raise ValueError("Your desired vehicle factory not found")


if __name__ == "__main__":
    Vehicle_factory = get_vehicle_factory("truck")
    vehicle = Vehicle_factory.create_vehicle()
    vehicle.move()
