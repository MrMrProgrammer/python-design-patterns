from abc import ABC, abstractmethod

# region command class


class RemoteControlCommand(ABC):
    @abstractmethod
    def execute(self):
        raise NotImplementedError


# endregion

# region device interface


class Device(ABC):
    def turn_on(self, *args, **kwargs):
        raise NotImplementedError

    def turn_off(self, *args, **kwargs):
        raise NotImplementedError


# endregion

# region devices


class TV(Device):
    def turn_on(self, *args, **kwargs):
        print("TV is on")

    def turn_off(self, *args, **kwargs):
        print("TV is off")


class DVDPlayer(Device):
    def turn_on(self, *args, **kwargs):
        print("DVD Player is on")

    def turn_off(self, *args, **kwargs):
        print("DVD Player is off")


# endregion

# region commands


class TurnOnCommand(RemoteControlCommand):
    def __init__(self, device: Device):
        self.device = device

    def execute(self):
        self.device.turn_on()


class TurnOffCommand(RemoteControlCommand):
    def __init__(self, device: Device):
        self.device = device

    def execute(self):
        self.device.turn_off()


# endregion

# region invoker


class RemoteControl:
    def __init__(self):
        self.commands = {}

    def add_command(self, command_name: str, command: RemoteControlCommand):
        self.commands[command_name] = command

    def execute_command(self, command_name: str):
        if command_name in self.commands:
            self.commands[command_name].execute()
        else:
            raise KeyError(f"Command {command_name} does not found")


# endregion

# region client


if __name__ == "__main__":
    tv = TV()
    dvd_player = DVDPlayer()
    remote_control = RemoteControl()

    remote_control.add_command("turn_on_tv", TurnOnCommand(tv))
    remote_control.add_command("turn_off_tv", TurnOffCommand(tv))

    remote_control.add_command("turn_on_dvd", TurnOnCommand(dvd_player))
    remote_control.add_command("turn_off_dvd", TurnOffCommand(dvd_player))

    for key, value in remote_control.commands.items():
        print(f"command name is: {key}")

    remote_control.execute_command(input("enter your command: "))


# endregion
