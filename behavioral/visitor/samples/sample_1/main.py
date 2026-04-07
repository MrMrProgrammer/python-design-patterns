from abc import ABC, abstractmethod
from dataclasses import dataclass

# region element interfaces


class SmartDevice(ABC):
    @abstractmethod
    def accept(self, visitor: 'SmartHomeVisitor'):
        pass


# endregion

# region concrete elements


@dataclass
class SmartLight(SmartDevice):
    name: str
    brightness: int = 50
    is_on: bool = False

    def accept(self, visitor: 'SmartHomeVisitor'):
        return visitor.visit_light(self)

    def set_brightness(self, level: int):
        self.brightness = max(0, min(100, level))


@dataclass
class SmartThermostat(SmartDevice):
    name: str
    current_temp: float
    target_temp: float = 22.0
    mode: str = 'heat'

    def accept(self, visitor: 'SmartHomeVisitor'):
        return visitor.visit_thermostat(self)

    def set_temperature(self, temp: float):
        self.target_temp = temp


@dataclass
class SmartLock(SmartDevice):
    name: str
    is_locked: bool = True
    battery_level: int = 100

    def accept(self, visitor: 'SmartHomeVisitor'):
        return visitor.visit_lock(self)


# endregion

# region visitor


class SmartHomeVisitor(ABC):
    @abstractmethod
    def visit_light(self, light: SmartLight):
        pass

    @abstractmethod
    def visit_thermostat(self, thermostat: SmartThermostat):
        pass

    @abstractmethod
    def visit_lock(self, lock: SmartLock):
        pass


# endregion

# region concrete visitors


class StatusReportVisitor(SmartHomeVisitor):
    def visit_light(self, light: SmartLight):
        status = 'ON' if light.is_on else 'OFF'
        return f'{light.name}: {status} (Brightness: {light.brightness}%)'

    def visit_thermostat(self, thermostat: SmartThermostat):
        return (f'{thermostat.name}: current {thermostat.current_temp} C / '
                f'Target {thermostat.target_temp} C. ({thermostat.mode})')

    def visit_lock(self, lock: SmartLock):
        status = 'LOCKED' if lock.is_locked else 'UNLOCKED'
        return f'{lock.name}: {status} (Battery: {lock.battery_level}%)'


class AutomationVisitor(SmartHomeVisitor):
    def __init__(self, time_of_day: str, outside_temp: float):
        # morning, day, evening, night
        self.time_of_day = time_of_day
        self.outside_temp = outside_temp

    def visit_light(self, light: SmartLight):
        if self.time_of_day == 'night':
            light.is_on = False
        elif self.time_of_day in ['morning', 'evening']:
            light.is_on = True
            light.set_brightness(70)
        else:
            light.is_on = True
            light.set_brightness(30)

    def visit_thermostat(self, thermostat: SmartThermostat):
        if self.outside_temp < 15:
            thermostat.mode = 'heat'
        elif self.outside_temp > 25:
            thermostat.mode = 'cool'
        else:
            thermostat.mode = 'auto'

        if self.time_of_day == 'night':
            thermostat.set_temperature(
                18.0 if thermostat.mode == 'heat' else 25.0
            )
        elif self.time_of_day == 'morning':
            thermostat.set_temperature(
                21.0 if thermostat.mode == 'heat' else 24.0
            )

    def visit_lock(self, lock: SmartLock):
        if self.time_of_day == 'night':
            lock.is_locked = True


# endregion

# region client code


class SmartHome:
    def __init__(self):
        self.devices: list[SmartDevice] = []

    def add_device(self, device: SmartDevice):
        self.devices.append(device)

    def apply_visitor(self, visitor: 'SmartHomeVisitor'):
        results = []
        for device in self.devices:
            result = device.accept(visitor)
            if result:
                results.append(result)

        return results


if __name__ == '__main__':
    print('setting up smart home ...')
    home = SmartHome()
    home.add_device(SmartLight('Living room lights'))
    home.add_device(SmartThermostat('Main thermostat', 20.5))
    home.add_device(SmartLock('Front door lock'))

    print('\ncurrent status:')
    status_visitor = StatusReportVisitor()
    for report in home.apply_visitor(status_visitor):
        print(report)

    print('\nApplying automation ...')
    automation_visitor = AutomationVisitor('evening', 18.0)
    home.apply_visitor(automation_visitor)

    for report in home.apply_visitor(status_visitor):
        print(report)


# endregion
