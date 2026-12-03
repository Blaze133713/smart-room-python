import math


class BasicLight:
    def __init__(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False


class SecureLight(BasicLight):
    pass


class BasicClimate:
    def __init__(self):
        self.current_temperature = 22
        self.target_temperature = 22
        self.mode = "off"
        self.step_size = 0.5

    def set_temperature(self, temperature):
        if isinstance(temperature, bool):
            raise ValueError("Температура должна быть числом")

        if not isinstance(temperature, (int, float)):
            raise ValueError("Температура должна быть числом")

        if not math.isfinite(temperature):
            raise ValueError("Температура должна быть конечным числом")

        if not 16 <= temperature <= 30:
            raise ValueError("Температура должна быть от 16 до 30 градусов")

        self.target_temperature = temperature

    def set_mode(self, mode):
        if mode not in ("off", "auto", "heating", "cooling"):
            raise ValueError("Неизвестный режим климата")

        self.mode = mode

    def step(self):
        if self.mode == "off":
            return

        current = self.current_temperature
        target = self.target_temperature

        if current < target and self.mode in ("auto", "heating"):
            self.current_temperature = min(
                current + self.step_size, target
            )

        elif current > target and self.mode in ("auto", "cooling"):
            self.current_temperature = max(
                current - self.step_size, target
            )


class EcoClimate(BasicClimate):
    def __init__(self):
        super().__init__()
        self.step_size = 0.25


class StandardLock:
    def __init__(self):
        self.is_locked = True

    def lock(self):
        self.is_locked = True

    def unlock(self, fingerprint=""):
        self.is_locked = False
        return True


class BiometricLock(StandardLock):
    def __init__(self, fingerprint):
        super().__init__()

        if not isinstance(fingerprint, str):
            raise ValueError("Отпечаток должен быть строкой")

        if not fingerprint.strip():
            raise ValueError("Отпечаток не должен быть пустым")

        self.fingerprint = fingerprint.strip()

    def unlock(self, fingerprint=""):
        if not isinstance(fingerprint, str):
            return False

        if fingerprint.strip() != self.fingerprint:
            return False

        self.is_locked = False
        return True