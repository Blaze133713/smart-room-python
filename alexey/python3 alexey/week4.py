from abc import ABC, abstractmethod


class Lock:
    def __init__(self):
        self.is_locked = True

    def lock(self):
        self.is_locked = True
        print("Замок заблокирован")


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


class LockCreator(ABC):
    @abstractmethod
    def create_lock(self):
        pass

    def prepare_lock(self):
        new_lock = self.create_lock()
        new_lock.lock()
        return new_lock


class StandardLockCreator(LockCreator):
    def create_lock(self):
        return StandardLock()


class BiometricLockCreator(LockCreator):
    def create_lock(self):
        return BiometricLock("alexey")


def main():
    print("Обычный замок:")
    creator = StandardLockCreator()
    lock = creator.prepare_lock()
    lock.unlock()
    lock.lock()

    print("\nБиометрический замок:")
    creator = BiometricLockCreator()
    lock = creator.prepare_lock()
    lock.unlock("guest")
    lock.unlock("alexey")
    lock.lock()


if __name__ == "__main__":
    main()
