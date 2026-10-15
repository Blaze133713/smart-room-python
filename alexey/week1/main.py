# Smart Room — неделя 1
# Участник 1: Алексей

# Свет: включён / выключен.
# Кондиционер: включён / выключен, заданная температура.
# Дверной замок: заблокирован / разблокирован.

light_on = False
ac_on = False
target_temperature = 22
door_locked = True

print("Smart Room")
print("Начальные состояния:")
print("Свет включён:", light_on)
print("Кондиционер включён:", ac_on)
print("Заданная температура:", target_temperature)
print("Дверь заблокирована:", door_locked)

# Включаем устройства и разблокируем дверь.
light_on = True
ac_on = True
target_temperature = 24
door_locked = False

print()
print("После изменения:")

if light_on:
    print("Свет включён")
else:
    print("Свет выключен")

if ac_on:
    print("Кондиционер включён")
else:
    print("Кондиционер выключен")

print("Заданная температура:", target_temperature)

if door_locked:
    print("Дверь заблокирована")
else:
    print("Дверь разблокирована")

# Выключаем устройства и блокируем дверь.
light_on = False
ac_on = False
door_locked = True

print()
print("Итоговые состояния:")
print("Свет включён:", light_on)
print("Кондиционер включён:", ac_on)
print("Дверь заблокирована:", door_locked)
