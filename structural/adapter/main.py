class USPowerOutlet:
    def output_120v(self):
        print("providing 120 volt")
        return 120


class EuropeanPowerSocket:
    def output_230v(self):
        print("providing 230 volt")
        return 230


class EuropeanToUSAdapter(EuropeanPowerSocket):
    def __init__(self, european_power_socket: EuropeanPowerSocket) -> None:
        self.european_power_socket = european_power_socket

    def output_120v(self):
        volts = self.european_power_socket.output_230v()
        print(f"converting {volts}V to 120V")
        return volts / 1.9167


class AmericanDevice:
    def __init__(self, power_source) -> None:
        self.power_source = power_source

    def charge(self):
        volts = self.power_source.output_120v()

        if volts == 120:
            print("Device is charging properly!")
        else:
            print(f"Warning!: {volts}V detected. Device may be damaged")


if __name__ == "__main__":
    print("=== using us power outlet ===")
    us_outlet = USPowerOutlet()
    us_device = AmericanDevice(us_outlet)
    us_device.charge()

    print("=== using european power socket using adapter ===")
    euro_socket = EuropeanPowerSocket()
    adapter = EuropeanToUSAdapter(euro_socket)
    us_device_with_adapter = AmericanDevice(adapter)
    us_device_with_adapter.charge()
