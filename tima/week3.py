# Week 3 - Smart Room
# Participant 2: Sensors

# Parent class
class Sensor:
    def __init__(self, name):
        self.name = name

    def get_reading(self):
        pass


# Temperature sensor
class TemperatureSensor(Sensor):
    def __init__(self, temperature):
        super().__init__("Temperature Sensor")
        self.temperature = temperature

    def get_reading(self):
        return self.temperature


# Motion sensor
class MotionSensor(Sensor):
    def __init__(self, motion_detected):
        super().__init__("Motion Sensor")
        self.motion_detected = motion_detected

    def get_reading(self):
        return self.motion_detected


# Create objects
temperature_sensor = TemperatureSensor(22)
motion_sensor = MotionSensor(True)

# Display readings
print("=== Smart Room Sensors ===")

print(
    temperature_sensor.name,
    ":",
    temperature_sensor.get_reading(),
    "°C"
)

print(
    motion_sensor.name,
    ":",
    motion_sensor.get_reading()
)
