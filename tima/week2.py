# Week 2 - Smart Room
# Participant 2: Sensors

class TemperatureSensor:
    def __init__(self, temperature):
        self.temperature = temperature

    def show_temperature(self):
        print("Temperature:", self.temperature, "°C")


sensor = TemperatureSensor(22)
sensor.show_temperature()
