
# Smart Room - Week 5
# Kankozha Temirlan
# Abstract Factory - Device Families

from abc import ABC, abstractmethod


# Обычное освещение
class BasicLight:
    def turn_on(self):
        print("Обычный свет включён")


# Защищённое освещение
class SecureLight:
    def turn_on(self):
        print("Защищённый свет включён")


# Демонстрационные классы климата
class BasicClimate:
    def start(self):
        print("Обычный климат включён")


class SecureClimate:
    def start(self):
        print("Защищённый климат включён")


# Демонстрационные классы замков
class BasicLock:
    def lock(self):
        print("Обычный замок закрыт")


class SecureLock:
    def lock(self):
        print("Защищённый замок закрыт")


# Общая фабрика устройств
class RoomDeviceFactory(ABC):

    @abstractmethod
    def create_light(self):
        pass

    @abstractmethod
    def create_climate(self):
        pass

    @abstractmethod
    def create_lock(self):
        pass


# Фабрика обычных устройств
class BasicRoomFactory(RoomDeviceFactory):

    def create_light(self):
        return BasicLight()

    def create_climate(self):
        return BasicClimate()

    def create_lock(self):
        return BasicLock()


# Фабрика защищённых устройств
class SecureRoomFactory(RoomDeviceFactory):

    def create_light(self):
        return SecureLight()

    def create_climate(self):
        return SecureClimate()

    def create_lock(self):
        return SecureLock()


# Проверка работы фабрик
def show_room(factory):
    light = factory.create_light()
    climate = factory.create_climate()
    door_lock = factory.create_lock()

    light.turn_on()
    climate.start()
    door_lock.lock()


print("=== SMART ROOM - НЕДЕЛЯ 5 ===")

print("\nКомната Basic:")
show_room(BasicRoomFactory())

print("\nКомната Secure:")
show_room(SecureRoomFactory())
