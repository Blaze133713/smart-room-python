# Smart Room - Week 1
# Kankozha Temirlan
# Lighting architecture

class Light:
    def __init__(self, name, light_type):
        self.name = name
        self.light_type = light_type
        self.is_on = False

    def turn_on(self):
        self.is_on = True
        print(self.name, "- Light ON")

    def turn_off(self):
        self.is_on = False
        print(self.name, "- Light OFF")

    def show_status(self):
        print("Device:", self.name)
        print("Type:", self.light_type)
        print("Status:", "ON" if self.is_on else "OFF")


basic_light = Light("Living Room Light", "Basic")
secure_light = Light("Entrance Light", "Secure")

print("=== SMART ROOM - WEEK 1 ===")

basic_light.turn_on()
basic_light.show_status()

print()

secure_light.turn_on()
secure_light.turn_off()
secure_light.show_status()
