
# Smart Room - Week 4
# Kankozha Temirlan
# Factory Method - Lighting

from abc import ABC, abstractmethod


# Общий класс освещения
class Light(ABC):
    @abstractmethod
    def turn_on(self):
        pass


# Обычное освещение
class BasicLight(Light):
    def turn_on(self):
        print("Обычный свет включён")


# Защищённое освещение
class SecureLight(Light):
    def turn_on(self):
        print("Защищённый свет включён")
        print("Проверка безопасности выполнена (демонстрация)")


# Общая фабрика освещения
class LightFactory(ABC):
    @abstractmethod
    def create_light(self):
        pass

    def start_light(self):
        light = self.create_light()
        light.turn_on()


# Фабрика обычного освещения
class BasicLightFactory(LightFactory):
    def create_light(self):
        return BasicLight()


# Фабрика защищённого освещения
class SecureLightFactory(LightFactory):
    def create_light(self):
        return SecureLight()


print("=== SMART ROOM - НЕДЕЛЯ 4 ===")

basic_factory = BasicLightFactory()
secure_factory = SecureLightFactory()

print("\nОбычное освещение:")
basic_factory.start_light()

print("\nЗащищённое освещение:")
secure_factory.start_light()
