from devices import (
    BasicLight,
    SecureLight,
    BasicClimate,
    EcoClimate,
    StandardLock,
    BiometricLock,
)


def main():
    for light_class in (BasicLight, SecureLight):
        light = light_class()
        assert light.is_on is False
        light.turn_on()
        assert light.is_on is True
        light.turn_off()
        assert light.is_on is False

    for climate_class, expected in (
        (BasicClimate, 22.5),
        (EcoClimate, 22.25),
    ):
        climate = climate_class()
        climate.set_temperature(24)
        climate.set_mode("auto")
        climate.step()
        assert climate.current_temperature == expected

        for _ in range(20):
            climate.step()
        assert climate.current_temperature == 24

        climate.set_temperature(20)
        climate.set_mode("heating")
        climate.step()
        assert climate.current_temperature == 24

        climate.set_mode("cooling")
        for _ in range(20):
            climate.step()
        assert climate.current_temperature == 20

        climate.set_mode("off")
        climate.set_temperature(25)
        climate.step()
        assert climate.current_temperature == 20

        for value in (True, "24", 40, float("nan")):
            try:
                climate.set_temperature(value)
            except ValueError:
                pass
            else:
                raise AssertionError("Принята неверная температура")

        assert climate.target_temperature == 25

        try:
            climate.set_mode("unknown")
        except ValueError:
            pass
        else:
            raise AssertionError("Принят неверный режим")

    lock = StandardLock()
    assert lock.is_locked is True
    assert lock.unlock() is True
    assert lock.is_locked is False
    lock.lock()
    assert lock.is_locked is True

    lock = BiometricLock("alexey")
    assert lock.unlock("guest") is False
    assert lock.is_locked is True
    assert lock.unlock("alexey") is True
    assert lock.is_locked is False
    assert lock.unlock("guest") is False
    assert lock.is_locked is False
    lock.lock()
    assert lock.is_locked is True

    for fingerprint in ("", "   ", None):
        try:
            BiometricLock(fingerprint)
        except ValueError:
            pass
        else:
            raise AssertionError("Принят неверный отпечаток")

    print("Все проверки устройств пройдены")


if __name__ == "__main__":
    main()