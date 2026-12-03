from full_code import Room, SmartRoomController
from interface import SmartRoomApp


def main():
    controller = SmartRoomController(Room())
    SmartRoomApp(controller).run()


if __name__ == '__main__':
    main()
