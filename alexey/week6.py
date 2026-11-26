from week5 import StandardLock, BiometricLock


class LockBuilder:
    def __init__(self):
        self.lock_type = None
        self.fingerprint = ""

    def choose_lock(self, lock_type):
        self.lock_type = lock_type

    def set_fingerprint(self, fingerprint):
        self.fingerprint = fingerprint.strip()

    def build(self):
        if self.lock_type == "standard":
            if self.fingerprint:
                raise ValueError("Обычному замку отпечаток не нужен")
            return StandardLock()

        if self.lock_type == "biometric":
            if not self.fingerprint:
                raise ValueError("Для биометрического замка нужен отпечаток")
            return BiometricLock(self.fingerprint)

        raise ValueError("Выберите замок: standard или biometric")


def main():
    builder = LockBuilder()
    builder.choose_lock("biometric")
    builder.set_fingerprint("alexey")

    try:
        lock = builder.build()
        lock.unlock("guest")
        lock.unlock("alexey")
        lock.lock()
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
