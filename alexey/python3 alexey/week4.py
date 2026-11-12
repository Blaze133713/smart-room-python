from abc import ABC, abstractmethod


class Lock(ABC):
    def __init__(self):
        self.is_locked = True

    def lock(self):
        self.is_locked = True

    @abstractmethod
    def unlock(self, fingerprint=None):
        pass

    def show_status(self):
        if self.is_locked:
            print("Замок заблокирован")
        else:
            print("Замок разблокирован")


class StandardLock(Lock):
    def unlock(self, fingerprint=None):
        self.is_locked = False
        return True


class BiometricLock(Lock):
    def __init__(self, owner_fingerprint):
        super().__init__()

        if (
            not isinstance(owner_fingerprint, str)
            or not owner_fingerprint.strip()
        ):
            raise ValueError("Нужен непустой идентификатор отпечатка")

        self.owner_fingerprint = owner_fingerprint

    def unlock(self, fingerprint=None):
        if fingerprint != self.owner_fingerprint:
            return False

        self.is_locked = False
        return True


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
    def __init__(self, owner_fingerprint):
        self.owner_fingerprint = owner_fingerprint

    def create_lock(self):
        return BiometricLock(self.owner_fingerprint)


def main():
    creators = [
        StandardLockCreator(),
        BiometricLockCreator("alexey"),
    ]

    for creator in creators:
        room_lock = creator.prepare_lock()

        print("\nТип:", type(room_lock).__name__)
        room_lock.show_status()
        assert room_lock.is_locked

        success = room_lock.unlock("alexey")
        assert success and not room_lock.is_locked
        room_lock.show_status()

        room_lock.lock()
        assert room_lock.is_locked
        room_lock.show_status()

        room_lock.lock()
        assert room_lock.is_locked

        another_lock = creator.create_lock()
        assert another_lock is not room_lock

    print("\nПроверка неправильного отпечатка:")
    biometric_lock = BiometricLockCreator("alexey").prepare_lock()

    success = biometric_lock.unlock("unknown")
    assert not success and biometric_lock.is_locked
    print("Доступ отклонён")
    biometric_lock.show_status()

    print("\nПроверка отсутствующего отпечатка:")
    success = biometric_lock.unlock()
    assert not success and biometric_lock.is_locked
    print("Доступ отклонён")

    print("\nПроверка пустого идентификатора:")
    try:
        BiometricLockCreator("").create_lock()
    except ValueError as error:
        print("Ошибка:", error)
    else:
        raise AssertionError("Пустой идентификатор должен отклоняться")

    print("\nВсе проверки пройдены.")


if __name__ == "__main__":
    main()
