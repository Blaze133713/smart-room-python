from abc import ABC, abstractmethod


class Lock(ABC):
    def __init__(self):
        self.is_locked = True

    def lock(self):
        self.is_locked = True
        print("Замок заблокирован")

    @abstractmethod
    def unlock(self, fingerprint=None):
        pass


class StandardLock(Lock):
    def unlock(self, fingerprint=None):
        self.is_locked = False
        print("Замок разблокирован")


class BiometricLock(Lock):
    def __init__(self, fingerprint):
        super().__init__()
        self.fingerprint = fingerprint

    def unlock(self, fingerprint=None):
        if fingerprint == self.fingerprint:
            self.is_locked = False
            print("Замок разблокирован")
        else:
            print("Доступ запрещён")


class RoomDeviceFactory(ABC):
    @abstractmethod
    def create_lock(self):
        pass


class BasicRoomFactory(RoomDeviceFactory):
    def create_lock(self):
        return StandardLock()


class SecureRoomFactory(RoomDeviceFactory):
    def create_lock(self):
        return BiometricLock("alexey")


def check_lock(factory):
    lock = factory.create_lock()
    lock.unlock("guest")
    print("Заблокирован:", lock.is_locked)
    lock.unlock("alexey")
    print("Заблокирован:", lock.is_locked)
    lock.lock()
    print("Заблокирован:", lock.is_locked)


def main():
    print("Семейство Basic:")
    check_lock(BasicRoomFactory())

    print("\nСемейство Secure:")
    check_lock(SecureRoomFactory())


if __name__ == "__main__":
    main()
