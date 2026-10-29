class SmartLight:
    def __init__(self, name):
        self.name = name
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def get_status(self):
        if self.is_on:
            return f"{self.name}: свет включен"
        return f"{self.name}: свет выключен"


class AirConditioner:
    def __init__(self, name, temperature=22):
        self.name = name
        self.is_on = False
        self.temperature = temperature

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_temperature(self, temperature):
        if 16 <= temperature <= 30:
            self.temperature = temperature
        else:
            print("Температура должна быть от 16 до 30 градусов")

    def get_status(self):
        if self.is_on:
            return f"{self.name}: включен, температура {self.temperature}°C"
        return f"{self.name}: выключен"


class DoorLock:
    def __init__(self, name):
        self.name = name
        self.is_locked = True

    def lock(self):
        self.is_locked = True

    def unlock(self):
        self.is_locked = False

    def get_status(self):
        if self.is_locked:
            return f"{self.name}: дверь заблокирована"
        return f"{self.name}: дверь разблокирована"


def main():
    light = SmartLight("Свет в комнате")
    conditioner = AirConditioner("Кондиционер")
    door_lock = DoorLock("Главная дверь")

    print("Начальное состояние:")
    print(light.get_status())
    print(conditioner.get_status())
    print(door_lock.get_status())

    light.turn_on()
    conditioner.turn_on()
    conditioner.set_temperature(20)
    door_lock.unlock()

    print("\nСостояние после изменений:")
    print(light.get_status())
    print(conditioner.get_status())
    print(door_lock.get_status())


if __name__ == "__main__":
    main()
