# smart_room_full.py
from abc import ABC, abstractmethod
import copy
from datetime import datetime
import json


# ==================== 1. УСТРОЙСТВА И ДАТЧИКИ (Недели 2–3) ====================

class Device:
    def __init__(self, name: str):
        self.name = name
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False


class Sensor:
    def __init__(self, name: str, value: float, unit: str):
        self.name = name
        self.value = value
        self.unit = unit


# ==================== 2. КЛИМАТ И ФАБРИКИ (Недели 4–5) ====================

class IClimate(ABC):
    def __init__(self, temp: float, mode: str = "auto"):
        self.temperature = temp
        self.mode = mode

    @abstractmethod
    def set_temperature(self, temp: float):
        pass

    def set_mode(self, mode: str):
        if mode not in ("auto", "heating", "cooling", "off"):
            raise ValueError("Недопустимый режим климата")
        self.mode = mode


class StandardClimate(IClimate):
    def __init__(self):
        super().__init__(22.0, "auto")

    def set_temperature(self, temp: float):
        if not (16.0 <= temp <= 30.0):
            raise ValueError("Стандартный климат: температура от 16 до 30°C")
        self.temperature = float(temp)


class EcoClimate(IClimate):
    def __init__(self):
        super().__init__(20.0, "auto")

    def set_temperature(self, temp: float):
        if not (18.0 <= temp <= 25.0):
            raise ValueError("Эко-климат: температура от 18 до 25°C")
        self.temperature = float(temp)


class ClimateFactory:
    """Объединяет Factory Method и Abstract Factory для создания климата."""
    @staticmethod
    def create(climate_type: str) -> IClimate:
        if climate_type == "eco":
            return EcoClimate()
        if climate_type == "standard":
            return StandardClimate()
        raise ValueError("Неизвестный тип климата (выберите 'standard' или 'eco')")


# ==================== 3. BUILDER КОНФИГУРАЦИИ (Неделя 6) ====================

class RoomConfig:
    def __init__(self, climate_type: str, temperature: float, climate_mode: str, devices: dict):
        self.climate_type = climate_type
        self.temperature = temperature
        self.climate_mode = climate_mode
        self.devices = devices  # {"Основной свет": True, ...}

    def to_dict(self) -> dict:
        return {
            "climate_type": self.climate_type,
            "temperature": self.temperature,
            "climate_mode": self.climate_mode,
            "devices": copy.deepcopy(self.devices),
        }


class RoomConfigBuilder:
    def __init__(self):
        self.climate_type = "standard"
        self.temperature = None
        self.climate_mode = None
        self.devices = {}

    def set_climate(self, temperature: float, mode: str, climate_type: str = "standard"):
        self.climate_type = climate_type
        self.temperature = temperature
        self.climate_mode = mode.lower()
        return self

    def set_device(self, name: str, is_on: bool):
        self.devices[name] = bool(is_on)
        return self

    def build(self) -> RoomConfig:
        if self.temperature is None or self.climate_mode is None:
            raise ValueError("Необходимо настроить климат!")
        if not isinstance(self.temperature, (int, float)) or isinstance(self.temperature, bool):
            raise ValueError("Температура должна быть числом!")
        if not (16 <= self.temperature <= 30):
            raise ValueError("Температура должна быть от 16 до 30 градусов!")
        if self.climate_mode not in ("auto", "heating", "cooling", "off"):
            raise ValueError("Некорректный режим климата!")
        return RoomConfig(self.climate_type, float(self.temperature), self.climate_mode, self.devices)


# ==================== 4. КОМНАТА, КОНТРОЛЛЕР И JSON (Недели 3, 7–9) ====================

class Room:
    def __init__(self, name: str, climate: IClimate = None):
        self.name = name
        self.devices = []
        self.sensors = []
        self.climate = climate or StandardClimate()

    def add_device(self, device: Device):
        self.devices.append(device)

    def add_sensor(self, sensor: Sensor):
        self.sensors.append(sensor)


class SmartRoomController:
    def __init__(self, room: Room):
        self.room = room
        self.configs = {}
        self.active_config = None

    def save_built_config(self, name: str, config: RoomConfig):
        self.configs[name] = config.to_dict()

    def copy_config(self, source_name: str, new_name: str) -> dict:
        self.configs[new_name] = copy.deepcopy(self.configs[source_name])
        return self.configs[new_name]

    def apply_config(self, name: str):
        cfg = self.configs[name]
        self.room.climate = ClimateFactory.create(cfg["climate_type"])
        self.room.climate.set_temperature(cfg["temperature"])
        self.room.climate.set_mode(cfg["climate_mode"])

        for dev in self.room.devices:
            if dev.name in cfg["devices"]:
                dev.turn_on() if cfg["devices"][dev.name] else dev.turn_off()
        self.active_config = name

    def get_metrics(self) -> dict:
        return {
            "room": self.room.name,
            "temp": self.room.climate.temperature,
            "climate_mode": self.room.climate.mode,
            "active_config": self.active_config,
            "devices": {d.name: d.is_on for d in self.room.devices},
            "sensors": {s.name: f"{s.value} {s.unit}" for s in self.room.sensors},
            "updated": datetime.now().strftime("%H:%M:%S"),
        }

    def save_to_file(self, filename: str = "room_state.json"):
        data = {
            "room_name": self.room.name,
            "climate": {
                "type": "eco" if isinstance(self.room.climate, EcoClimate) else "standard",
                "temp": self.room.climate.temperature,
                "mode": self.room.climate.mode,
            },
            "devices": {d.name: d.is_on for d in self.room.devices},
            "configs": self.configs,
            "active_config": self.active_config,
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self, filename: str = "room_state.json"):
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.room.name = data["room_name"]
        self.room.climate = ClimateFactory.create(data["climate"]["type"])
        self.room.climate.set_temperature(data["climate"]["temp"])
        self.room.climate.set_mode(data["climate"]["mode"])
        for dev in self.room.devices:
            if dev.name in data["devices"]:
                dev.turn_on() if data["devices"][dev.name] else dev.turn_off()
        self.configs = data["configs"]
        self.active_config = data["active_config"]


# ==================== ДЕМОНСТРАЦИЯ И ПРОВЕРКА ====================

if __name__ == "__main__":
    # 1. Создаём комнату, устройства и датчики
    room = Room("Умная комната", ClimateFactory.create("standard"))
    room.add_device(Device("Основной свет"))
    room.add_device(Device("RGB Подсветка"))
    room.add_device(Device("Электронные шторы"))
    room.add_sensor(Sensor("Температура", 22.5, "°C"))

    controller = SmartRoomController(room)

    # 2. Собираем конфигурации через Builder
    work_cfg = (
        RoomConfigBuilder()
        .set_climate(21.0, "auto", "standard")
        .set_device("Основной свет", True)
        .set_device("RGB Подсветка", False)
        .build()
    )
    relax_cfg = (
        RoomConfigBuilder()
        .set_climate(20.0, "auto", "eco")
        .set_device("Основной свет", False)
        .set_device("RGB Подсветка", True)
        .set_device("Электронные шторы", True)
        .build()
    )

    controller.save_built_config("Рабочий", work_cfg)
    controller.save_built_config("Релакс", relax_cfg)

    # 3. Копируем конфигурацию и проверяем независимость
    copy_cfg = controller.copy_config("Рабочий", "Рабочий_Копия")
    copy_cfg["temperature"] = 24.0
    assert controller.configs["Рабочий"]["temperature"] == 21.0

    # 4. Применяем режим, сохраняем в JSON и восстанавливаем
    controller.apply_config("Релакс")
    controller.save_to_file("room_state.json")

    restored_room = Room("Пустая")
    restored_room.add_device(Device("Основной свет"))
    restored_room.add_device(Device("RGB Подсветка"))
    restored_room.add_device(Device("Электронные шторы"))

    restored_ctrl = SmartRoomController(restored_room)
    restored_ctrl.load_from_file("room_state.json")

    print("Показатели после загрузки:", restored_ctrl.get_metrics())
    print("Сохранённые конфиги:", list(restored_ctrl.configs.keys()))