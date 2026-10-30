# Smart Room - Week 2
# Kankozha Temirlan
# Singleton and lighting settings

class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.default_brightness = 70
            cls._instance.default_light_state = False

        return cls._instance


class Light:
    def __init__(self, name):
        self.name = name
        self.config = AppConfig()
        self.is_on = self.config.default_light_state
        self.brightness = self.config.default_brightness

    def turn_on(self):
        self.is_on = True
        print(self.name, "- Light ON")

    def show_status(self):
        print("Light:", self.name)
        print("Status:", "ON" if self.is_on else "OFF")
        print("Brightness:", self.brightness, "%")


print("=== SMART ROOM - WEEK 2 ===")

config1 = AppConfig()
config2 = AppConfig()

print("Same config object:", config1 is config2)

light = Light("Living Room Light")
light.turn_on()
light.show_status()
