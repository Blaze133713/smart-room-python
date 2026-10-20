# Week 1 - Smart Room
# Participant 2: Sensors

# Temperature sensor
temperature = 22

print("=== Датчик температры ===")
print("Текущая температура:", temperature, "°C")

# Temperature events
if temperature > 25:
    print("Событие: Температура слишком высокая!")
elif temperature < 18:
    print("Событие: Температура слишком низкая!")
else:
    print("Событие: Температура в норме.")

# Motion sensor
motion_detected = True

print("\n=== Датчик движения ===")

if motion_detected:
    print("Событие: Движение обноружено!")
else:
    print("Событие: Движение не обноружено.")
