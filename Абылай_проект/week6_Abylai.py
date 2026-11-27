class RoomConfig:
    def __init__(self, temperature, climate_mode):
        self.temperature = temperature
        self.climate_mode = climate_mode


class RoomConfigBuilder:
    def __init__(self):
        self.temperature = None
        self.climate_mode = None

    # Шаг настройки климата
    def set_climate(self, temperature, mode):
        self.temperature = temperature
        self.climate_mode = mode.lower()
        return self

    # Проверка и создание конфигурации
    def build(self):
        if self.temperature is None or self.climate_mode is None:
            raise ValueError("Необходимо настроить климат!")

        if not isinstance(self.temperature, (int, float)) or isinstance(self.temperature, bool):
            raise ValueError("Температура должна быть числом!")

        if not 16 <= self.temperature <= 30:
            raise ValueError("Температура должна быть от 16 до 30 градусов!")

        if self.climate_mode not in ["auto", "heating", "cooling", "off"]:
            raise ValueError("Некорректный режим климата!")

        return RoomConfig(self.temperature, self.climate_mode)


# Использование Builder
builder = RoomConfigBuilder()

config = builder.set_climate(22, "auto").build()

print("Конфигурация успешно создана!")
print("Температура:", config.temperature)
print("Режим климата:", config.climate_mode)