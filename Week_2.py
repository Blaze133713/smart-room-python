class Device:
    """Базовый класс для всех устройств и датчиков в комнате."""
    def __init__(self, name: str):
        self.name = name
        self.is_on = False

    def turn_on(self):
        self.is_on = True
        print(f"[{self.name}] Устройство включено.")

    def turn_off(self):
        self.is_on = False
        print(f"[{self.name}] Устройство выключено.")


class Room:
    """Модель комнаты, организующая хранение и управление устройствами и датчиками."""
    def __init__(self, name: str):
        self.name = name
        # Хранилище для устройств и датчиков (коллекция)
        self.devices = []

    def add_device(self, device: Device):
        """Добавить устройство или датчик в комнату."""
        self.devices.append(device)
        print(f"Устройство '{device.name}' успешно добавлено в комнату '{self.name}'.")

    def remove_device(self, device_name: str):
        """Удалить устройство из комнаты по его имени."""
        for device in self.devices:
            if device.name == device_name:
                self.devices.remove(device)
                print(f"Устройство '{device_name}' удалено из комнаты.")
                return
        print(f"Устройство с именем '{device_name}' не найдено.")

    def list_devices(self):
        """Вывести список всех устройств и их текущий статус (интерфейс из 1-й недели)."""
        print(f"\n--- Состояние комнаты: {self.name} ---")
        if not self.devices:
            print("В комнате пока нет подключенных устройств.")
        else:
            for dev in self.devices:
                status = "🟢 Включено" if dev.is_on else "🔴 Выключено"
                print(f"• {dev.name} — Статус: {status}")
        print("-" * 35 + "\n")


# Блок для тестирования в VS Code
if __name__ == "__main__":
    # 1. Создаем нашу комнату
    my_room = Room("Комната студента")

    # 2. Создаем устройства, опираясь на режимы из 1-й недели
    main_light = Device("Основной свет")
    rgb_backlight = Device("RGB Подсветка")
    air_conditioner = Device("Кондиционер")
    curtains = Device("Электронные шторы")

    # 3. Добавляем их в хранилище комнаты
    my_room.add_device(main_light)
    my_room.add_device(rgb_backlight)
    my_room.add_device(air_conditioner)
    my_room.add_device(curtains)

    # 4. Проверяем список устройств
    my_room.list_devices()

    # 5. Пример управления конкретным устройством
    rgb_backlight.turn_on()
    my_room.list_devices()