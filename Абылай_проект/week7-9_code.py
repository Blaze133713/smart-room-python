# smart_room_simple.py
import copy
import json
from datetime import datetime


class Climate:
    def __init__(self, temp=22.0, mode="auto"):
        self.temp = temp
        self.mode = mode

    def set_temp(self, temp):
        if not (10.0 <= temp <= 35.0):
            raise ValueError("Температура должна быть от 10.0 до 35.0 °C")
        self.temp = temp

    def set_mode(self, mode):
        if mode not in ("cool", "heat", "auto", "off"):
            raise ValueError("Неверный режим климата")
        self.mode = mode


class ConfigBuilder:
    def __init__(self):
        self.config = {}

    def set_climate(self, temp, mode="auto"):
        self.config["climate"] = {"temp": temp, "mode": mode}
        return self

    def set_device(self, name, value):
        self.config[name] = value
        return self

    def build(self):
        if "climate" not in self.config:
            raise ValueError("Не задан климат")
        return copy.deepcopy(self.config)


class SmartRoomService:
    def __init__(self):
        self.climate = Climate()
        self.configs = {}
        self.active_config = None

    def build_config(self, name, temp, mode="auto", **devices):
        builder = ConfigBuilder().set_climate(temp, mode)
        for key, val in devices.items():
            builder.set_device(key, val)
        self.configs[name] = builder.build()
        self.active_config = name
        self.climate.set_temp(temp)
        self.climate.set_mode(mode)
        return self.configs[name]

    def copy_config(self, source_name, new_name):
        # copy.deepcopy создаёт независимую копию словаря
        self.configs[new_name] = copy.deepcopy(self.configs[source_name])
        return self.configs[new_name]

    def get_metrics(self):
        return {
            "temp": self.climate.temp,
            "mode": self.climate.mode,
            "active_config": self.active_config,
            "configs_count": len(self.configs),
            "updated": datetime.now().strftime("%H:%M:%S"),
        }

    def save_to_file(self, filename="room_data.json"):
        data = {
            "climate": {"temp": self.climate.temp, "mode": self.climate.mode},
            "configs": self.configs,
            "active_config": self.active_config,
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_from_file(self, filename="room_data.json"):
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.climate.set_temp(data["climate"]["temp"])
        self.climate.set_mode(data["climate"]["mode"])
        self.configs = data["configs"]
        self.active_config = data["active_config"]
        return data


if __name__ == "__main__":
    room = SmartRoomService()

    # 1. Сборка конфигурации и смена температуры
    room.build_config("Work", 21.0, "auto", light="bright")
    room.climate.set_temp(22.5)

    # 2. Независимое копирование конфигурации
    room.copy_config("Work", "Work_Copy")
    room.configs["Work_Copy"]["climate"]["temp"] = 19.0
    assert room.configs["Work"]["climate"]["temp"] == 21.0

    # 3. Сохранение и загрузка из JSON
    room.save_to_file("test_room.json")
    restored = SmartRoomService()
    restored.load_from_file("test_room.json")

    # 4. Вывод показателей
    print("Показатели:", restored.get_metrics())
    print("Оригинал Work:", restored.configs["Work"])
    print("Копия Work_Copy:", restored.configs["Work_Copy"])