from week5 import BasicRoomFactory, SecureRoomFactory


class Room:
    def __init__(self):
        self.light = None
        self.climate = None
        self.door_lock = None

    def show_room(self):
        if self.light is not None:
            self.light.turn_on()

        if self.climate is not None:
            self.climate.start()

        if self.door_lock is not None:
            self.door_lock.lock()


class RoomBuilder:
    def __init__(self, factory):
        self.factory = factory
        self.room = Room()

    def build_light(self):
        self.room.light = self.factory.create_light()
        return self

    def build_climate(self):
        self.room.climate = self.factory.create_climate()
        return self

    def build_lock(self):
        self.room.door_lock = self.factory.create_lock()
        return self

    def build(self):
        return self.room


print("=== SMART ROOM - НЕДЕЛЯ 6 ===")

basic_builder = RoomBuilder(BasicRoomFactory())

basic_room = (
    basic_builder
    .build_light()
    .build_climate()
    .build_lock()
    .build()
)

print("\nОбычная комната:")
basic_room.show_room()


secure_builder = RoomBuilder(SecureRoomFactory())

secure_room = (
    secure_builder
    .build_light()
    .build_climate()
    .build_lock()
    .build()
)

print("\nЗащищённая комната:")
secure_room.show_room()
