# Smart Room - Week 3
# Kankozha Temirlan
# Prototype and lighting configuration

import copy


class LightConfig:
    def __init__(self, name, brightness, settings):
        self.name = name
        self.brightness = brightness
        self.settings = settings

    def clone(self):
        return copy.deepcopy(self)

    def show_config(self):
        print("Name:", self.name)
        print("Brightness:", self.brightness, "%")
        print("Color:", self.settings["color"])
        print("Auto mode:", self.settings["auto_mode"])


print("=== SMART ROOM - WEEK 3 ===")

original = LightConfig(
    "Living Room Light",
    70,
    {
        "color": "White",
        "auto_mode": False
    }
)

copied = original.clone()

copied.name = "Bedroom Light"
copied.brightness = 40
copied.settings["color"] = "Yellow"
copied.settings["auto_mode"] = True

print("\nOriginal configuration:")
original.show_config()

print("\nCopied configuration:")
copied.show_config()
