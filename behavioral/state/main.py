from abc import ABC, abstractmethod

# region state


class TrafficLightState(ABC):
    @abstractmethod
    def handle(self, traffic_light: "TrafficLight"):
        raise NotImplementedError


# endregion

# region concrete states


class RedLight(TrafficLightState):
    def handle(self, traffic_light: "TrafficLight"):
        print("Red Light: Vehicles must stop.")
        traffic_light.state = GreenLight()


class GreenLight(TrafficLightState):
    def handle(self, traffic_light: "TrafficLight"):
        print("Green Light: Vehicles must go.")
        traffic_light.state = YellowLight()


class YellowLight(TrafficLightState):
    def handle(self, traffic_light: "TrafficLight"):
        print("Yellow Light: Vehicles should speed down.")
        traffic_light.state = RedLight()


# endregion

# region context


class TrafficLight:
    def __init__(self) -> None:
        self._state: TrafficLightState | None = None

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        self._state = value
        print(
            f"Traffic light state changed to {self._state.__class__.__name__}"
        )

    def switch(self):
        if self.state:
            self.state.handle(self)


# endregion

# region client code

if __name__ == "__main__":
    light = TrafficLight()
    light.state = RedLight()

    for _ in range(3):
        light.switch()

# endregion
