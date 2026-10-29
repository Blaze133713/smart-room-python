from abc import ABC, abstractmethod


class Device(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def activate(self):
        pass

    @abstractmethod
    def deactivate(self):
        pass

    @abstractmethod
    def get_status(self):
        pass


class SmartLight(Device):
    def __init__(self, name):
        super().__init__(name)
        self.is_on = False

    def activate(self):
        self.is_on = True
        print(f"{self.name}: свет включен")

    def deactivate(self):
        self.is_on = False
        print(f"{self.name}: свет выключен")

    def get_status(self):
        return "включен" if self.is_on else "выключен"


class AirConditioner(Device):
    def __init__(self, name, temperature=22):
        super().__init__(name)
        self.is_on = False
        self.temperature = temperature

    def activate(self):
        self.is_on = True
        print(f"{self.name}: включен на {self.temperature}°C")

    def deactivate(self):
        self.is_on = False
        print(f"{self.name}: выключен")

    def get_status(self):
        if self.is_on:
            return f"включен, {self.temperature}°C"
        return "выключен"


class DoorLock(Device):
    def __init__(self, name):
        super().__init__(name)
        self.is_locked = False

    def activate(self):
        self.is_locked = True
        print(f"{self.name}: дверь заблокирована")

    def deactivate(self):
        self.is_locked = False
        print(f"{self.name}: дверь разблокирована")

    def get_status(self):
        return "заблокирована" if self.is_locked else "разблокирована"


class DeviceCreator(ABC):
    @abstractmethod
    def create_device(self):
        pass


class LightCreator(DeviceCreator):
    def create_device(self):
        return SmartLight("Свет в комнате")


class AirConditionerCreator(DeviceCreator):
    def create_device(self):
        return AirConditioner("Кондиционер", 20)


class DoorLockCreator(DeviceCreator):
    def create_device(self):
        return DoorLock("Главная дверь")


def main():
    creators = [
        LightCreator(),
        AirConditionerCreator(),
        DoorLockCreator()
    ]

    devices = []

    for creator in creators:
        device = creator.create_device()
        devices.append(device)

    print("Активация разных устройств одним способом:")
    for device in devices:
        device.activate()

    print("\nОбщее состояние:")
    for device in devices:
        print(f"{device.name}: {device.get_status()}")


if __name__ == "__main__":
    main()
