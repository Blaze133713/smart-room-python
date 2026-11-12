
# Smart Room - Week 3
# Kankozha Temirlan
# Prototype - Lighting Configuration

import copy


class LightConfig:
    def __init__(self, name, brightness, settings):
        self.name = name
        self.brightness = brightness
        self.settings = settings

    def clone(self):
        return copy.deepcopy(self)

    def show_config(self):
        print("Название:", self.name)
        print("Яркость:", self.brightness, "%")
        print("Цвет:", self.settings["color"])
        print("Автоматический режим:", self.settings["auto_mode"])


print("=== SMART ROOM - НЕДЕЛЯ 3 ===")

original = LightConfig(
    "Свет в гостиной",
    70,
    {
        "color": "Белый",
        "auto_mode": False
    }
)

copied = original.clone()

copied.name = "Свет в спальне"
copied.brightness = 40
copied.settings["color"] = "Жёлтый"
copied.settings["auto_mode"] = True

print("\nОригинальные настройки:")
original.show_config()

print("\nСкопированные настройки:")
copied.show_config()

