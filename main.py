# Week 1 - Smart Room
# Participant 2: Sensors

# Temperature sensor
temperature = 22

print("=== Temperature Sensor ===")
print("Current temperature:", temperature, "°C")

# Temperature events
if temperature > 25:
    print("Event: Temperature is too high!")
elif temperature < 18:
    print("Event: Temperature is too low!")
else:
    print("Event: Temperature is normal.")

# Motion sensor
motion_detected = True

print("\n=== Motion Sensor ===")

if motion_detected:
    print("Event: Motion detected!")
else:
    print("Event: No motion detected.")
