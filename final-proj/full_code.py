from abc import ABC, abstractmethod
from copy import deepcopy
from datetime import datetime
import json
import math

from devices import BasicLight, SecureLight, BasicClimate, EcoClimate, StandardLock, BiometricLock


class Device:
    def __init__(self, name):
        self.name = name
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False


class Sensor:
    def __init__(self, name, value, unit):
        self.name = name
        self.value = value
        self.unit = unit


class ClimateFactory:
    @staticmethod
    def create(climate_type):
        if climate_type == 'standard':
            return BasicClimate()
        if climate_type == 'eco':
            return EcoClimate()
        raise ValueError('Неизвестный тип климата')


class RoomFactory(ABC):
    @abstractmethod
    def create_light(self):
        pass

    @abstractmethod
    def create_climate(self):
        pass

    @abstractmethod
    def create_lock(self):
        pass


class BasicRoomFactory(RoomFactory):
    def create_light(self):
        return BasicLight()

    def create_climate(self):
        return ClimateFactory.create('standard')

    def create_lock(self):
        return StandardLock()


class SecureRoomFactory(RoomFactory):
    def create_light(self):
        return SecureLight()

    def create_climate(self):
        return ClimateFactory.create('eco')

    def create_lock(self):
        return BiometricLock('alexey')


FACTORIES = {'Basic': BasicRoomFactory, 'Secure': SecureRoomFactory}
CLIMATE_TYPES = {'Basic': 'standard', 'Secure': 'eco'}
DEVICE_NAMES = ('Основной свет', 'RGB Подсветка', 'Электронные шторы')


class RoomConfig:
    def __init__(self, climate_type, temperature, climate_mode, devices,
                 family=None, door_locked=True, current_temperature=None):
        self.climate_type = climate_type
        self.temperature = temperature
        self.climate_mode = climate_mode
        self.devices = deepcopy(devices)
        self.family = family or ('Secure' if climate_type == 'eco' else 'Basic')
        self.door_locked = door_locked
        self.current_temperature = current_temperature

    def to_dict(self):
        return deepcopy(vars(self))


class RoomConfigBuilder:
    def __init__(self):
        self.climate_type = 'standard'
        self.temperature = None
        self.climate_mode = None
        self.devices = {}
        self.family = None
        self.door_locked = True
        self.current_temperature = None

    def set_climate(self, temperature, mode, climate_type='standard'):
        self.temperature = temperature
        self.climate_mode = mode
        self.climate_type = climate_type
        return self

    def set_device(self, name, is_on):
        if name not in DEVICE_NAMES or type(is_on) is not bool:
            raise ValueError('Некорректное состояние устройства')
        self.devices[name] = is_on
        return self

    def set_family(self, family):
        self.family = family
        return self

    def set_door(self, locked):
        self.door_locked = locked
        return self

    def set_current_temperature(self, temperature):
        self.current_temperature = temperature
        return self

    def build(self):
        family = self.family or ('Secure' if self.climate_type == 'eco' else 'Basic')
        if family not in FACTORIES or CLIMATE_TYPES[family] != self.climate_type:
            raise ValueError('Тип комнаты и климата не совпадают')
        climate = ClimateFactory.create(self.climate_type)
        climate.set_temperature(self.temperature)
        climate.set_mode(self.climate_mode)
        if type(self.door_locked) is not bool:
            raise ValueError('Некорректное состояние замка')
        if self.current_temperature is not None:
            climate.set_temperature(self.current_temperature)
        return RoomConfig(self.climate_type, self.temperature, self.climate_mode,
                          self.devices, family, self.door_locked, self.current_temperature)

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            raise ValueError('Ожидается объект конфигурации')
        builder = cls().set_climate(data['temperature'], data['climate_mode'], data['climate_type'])
        builder.set_family(data.get('family')).set_door(data.get('door_locked', True))
        builder.set_current_temperature(data.get('current_temperature'))
        for name, value in data['devices'].items():
            builder.set_device(name, value)
        return builder.build()


class Room:
    def __init__(self, name='Умная комната', family='Basic'):
        self.name = name
        self.rebuild(family)

    def rebuild(self, family):
        if family not in FACTORIES:
            raise ValueError('Неизвестный тип комнаты')
        factory = FACTORIES[family]()
        self.family = family
        self.light = factory.create_light()
        self.light.name = DEVICE_NAMES[0]
        self.climate = factory.create_climate()
        self.door = factory.create_lock()
        self.devices = [self.light, Device(DEVICE_NAMES[1]), Device(DEVICE_NAMES[2])]
        self.sensors = [Sensor('Температура', self.climate.current_temperature, '°C')]

    def update_sensor(self):
        self.sensors[0].value = self.climate.current_temperature


class SmartRoomController:
    def __init__(self, room):
        self.room = room
        self.configs = {}
        self.active_config = None
        self.journal = []
        self.record(f'Создана комната {room.family}')
        for name, family, temp, light, rgb, curtains in (
            ('Рабочий', 'Basic', 21, True, False, False),
            ('Релакс', 'Secure', 20, False, True, True),
        ):
            cfg = (RoomConfigBuilder().set_family(family)
                   .set_climate(temp, 'auto', CLIMATE_TYPES[family])
                   .set_device(DEVICE_NAMES[0], light)
                   .set_device(DEVICE_NAMES[1], rgb)
                   .set_device(DEVICE_NAMES[2], curtains).build())
            self.save_built_config(name, cfg)

    def record(self, text):
        self.journal.append(f'{datetime.now():%H:%M:%S}  {text}')
        self.journal = self.journal[-150:]

    def rebuild(self, family):
        self.room.rebuild(family)
        self.active_config = None
        self.record(f'Создана комната {family}')

    def toggle_device(self, name):
        for device in self.room.devices:
            if device.name == name:
                if device.is_on:
                    device.turn_off()
                else:
                    device.turn_on()
                self.record(f'{name}: {"вкл." if device.is_on else "выкл."}')
                return
        raise ValueError('Устройство не найдено')

    def toggle_light(self):
        self.toggle_device(DEVICE_NAMES[0])

    def set_climate(self, temperature, mode):
        mode = {'cool': 'cooling', 'heat': 'heating'}.get(mode, mode)
        candidate = ClimateFactory.create(CLIMATE_TYPES[self.room.family])
        candidate.set_temperature(temperature)
        candidate.set_mode(mode)
        self.room.climate.set_temperature(temperature)
        self.room.climate.set_mode(mode)
        self.record(f'Климат: цель {temperature} °C, режим {mode}')

    def lock_door(self):
        self.room.door.lock()
        self.record('Дверь заблокирована')

    def unlock_door(self, fingerprint=''):
        if not self.room.door.unlock(fingerprint):
            self.record('Отказ в доступе: неверный отпечаток')
            raise ValueError('Неверный отпечаток')
        self.record('Дверь разблокирована')
        return True

    def update_simulation(self):
        climate = self.room.climate
        before = climate.current_temperature
        climate.step()
        self.room.update_sensor()
        if before != climate.current_temperature and climate.current_temperature == climate.target_temperature:
            self.record(f'Достигнута температура {climate.target_temperature:g} °C')

    def get_state(self):
        room = self.room
        climate = room.climate
        return {'family': room.family, 'light_on': room.light.is_on,
                'climate_on': climate.mode != 'off', 'door_locked': room.door.is_locked,
                'temperature': climate.current_temperature,
                'target_temperature': climate.target_temperature,
                'mode': climate.mode, 'journal': list(self.journal),
                'devices': {d.name: d.is_on for d in room.devices},
                'active_config': self.active_config}

    def get_metrics(self):
        return {**self.get_state(), 'room': self.room.name,
                'temp': self.room.climate.current_temperature,
                'climate_mode': self.room.climate.mode,
                'sensors': {s.name: f'{s.value} {s.unit}' for s in self.room.sensors},
                'updated': datetime.now().strftime('%H:%M:%S')}

    def save_built_config(self, name, config):
        self.configs[name] = config.to_dict()

    def copy_config(self, source_name=None, new_name=None):
        if source_name is not None:
            if not new_name:
                raise ValueError('Укажите имя копии')
            self.configs[new_name] = deepcopy(self.configs[source_name])
            return self.configs[new_name]
        state = self.get_state()
        builder = (RoomConfigBuilder().set_family(state['family'])
                   .set_climate(state['target_temperature'], state['mode'], CLIMATE_TYPES[state['family']])
                   .set_door(state['door_locked']).set_current_temperature(state['temperature']))
        for name, value in state['devices'].items():
            builder.set_device(name, value)
        return builder.build().to_dict()

    def apply_config(self, config):
        name = config if isinstance(config, str) else None
        cfg = RoomConfigBuilder.from_dict(self.configs[name] if name is not None else config)
        room = Room(self.room.name, cfg.family)
        room.climate.set_temperature(cfg.temperature)
        room.climate.set_mode(cfg.climate_mode)
        room.climate.current_temperature = (self.room.climate.current_temperature
                                           if cfg.current_temperature is None else cfg.current_temperature)
        for device in room.devices:
            if cfg.devices.get(device.name, False):
                device.turn_on()
        if not cfg.door_locked:
            # Restoring a saved state in a local educational simulation, not real authentication.
            room.door.is_locked = False
        room.update_sensor()
        self.room = room
        self.active_config = name
        self.record(f'Применена конфигурация: {name or cfg.family}')

    def save_config(self, filename):
        data = {'version': 1, 'room_name': self.room.name, 'state': self.copy_config(),
                'configs': self.configs, 'active_config': self.active_config}
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=2, allow_nan=False)
        self.record('Конфигурация сохранена в JSON')

    def load_config(self, filename):
        with open(filename, encoding='utf-8') as file:
            data = json.load(file)
        if not isinstance(data, dict) or data.get('version') != 1:
            raise ValueError('Неподдерживаемый формат JSON')
        name = data['room_name']
        if not isinstance(name, str):
            raise ValueError('Некорректное имя комнаты')
        state = RoomConfigBuilder.from_dict(data['state']).to_dict()
        configs = {key: RoomConfigBuilder.from_dict(value).to_dict()
                   for key, value in data['configs'].items()}
        active = data['active_config']
        if active is not None and (not isinstance(active, str) or active not in configs):
            raise ValueError('Некорректная активная конфигурация')
        self.apply_config(state)
        self.room.name = name
        self.configs = configs
        self.active_config = active
        self.record('Конфигурация загружена из JSON')

    def save_to_file(self, filename='room_state.json'):
        self.save_config(filename)

    def load_from_file(self, filename='room_state.json'):
        self.load_config(filename)
