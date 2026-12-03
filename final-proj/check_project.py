import json
import tempfile
import unittest
from pathlib import Path

from devices import BasicLight, SecureLight, EcoClimate, BiometricLock
from full_code import Room, SmartRoomController, RoomConfigBuilder


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.controller = SmartRoomController(Room())
        self.c = self.controller

    def test_basic_devices(self):
        self.assertIsInstance(self.c.room.light, BasicLight)
        self.c.toggle_light()
        self.assertTrue(self.c.get_state()['light_on'])
        self.c.unlock_door()
        self.assertFalse(self.c.get_state()['door_locked'])
        self.c.lock_door()
        self.assertTrue(self.c.get_state()['door_locked'])

    def test_secure_and_biometrics(self):
        self.c.rebuild('Secure')
        self.assertIsInstance(self.c.room.light, SecureLight)
        self.assertIsInstance(self.c.room.climate, EcoClimate)
        self.assertIsInstance(self.c.room.door, BiometricLock)
        with self.assertRaises(ValueError):
            self.c.unlock_door('guest')
        self.assertTrue(self.c.get_state()['door_locked'])
        self.c.unlock_door('alexey')
        self.assertFalse(self.c.get_state()['door_locked'])

    def test_climate(self):
        self.c.set_climate(24, 'auto')
        self.c.update_simulation()
        self.assertEqual(self.c.get_state()['temperature'], 22.5)
        self.assertEqual(self.c.room.sensors[0].value, 22.5)
        for _ in range(10):
            self.c.update_simulation()
        self.assertEqual(self.c.get_state()['temperature'], 24)
        self.c.set_climate(20, 'cooling')
        self.c.update_simulation()
        self.assertEqual(self.c.get_state()['temperature'], 23.5)
        self.c.set_climate(30, 'off')
        self.c.update_simulation()
        self.assertEqual(self.c.get_state()['temperature'], 23.5)
        before = self.c.copy_config()
        with self.assertRaises(ValueError):
            self.c.set_climate(25, 'invalid')
        self.assertEqual(self.c.copy_config(), before)

    def test_copy_restore_and_presets(self):
        self.c.apply_config('Рабочий')
        self.assertTrue(self.c.get_state()['light_on'])
        copied = self.c.copy_config()
        self.c.apply_config('Релакс')
        self.assertEqual(self.c.get_state()['family'], 'Secure')
        self.assertTrue(self.c.get_state()['devices']['RGB Подсветка'])
        self.assertTrue(self.c.get_state()['devices']['Электронные шторы'])
        self.c.apply_config(copied)
        self.assertEqual(self.c.copy_config(), copied)
        named_copy = self.c.copy_config('Рабочий', 'Копия')
        named_copy['devices']['Основной свет'] = False
        self.assertTrue(self.c.configs['Рабочий']['devices']['Основной свет'])

    def test_builder(self):
        builder = RoomConfigBuilder().set_climate(23, 'auto').set_device('Основной свет', True)
        config = builder.build()
        builder.set_device('Основной свет', False)
        self.assertTrue(config.devices['Основной свет'])
        with self.assertRaises(ValueError):
            RoomConfigBuilder().set_climate(50, 'auto').build()

    def test_json_roundtrip_and_bad_json(self):
        self.c.apply_config('Релакс')
        self.c.unlock_door('alexey')
        self.c.update_simulation()
        expected = self.c.copy_config()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'room.json'
            self.c.save_config(path)
            restored = SmartRoomController(Room())
            restored.load_config(path)
            self.assertEqual(restored.copy_config(), expected)
            self.assertEqual(restored.active_config, 'Релакс')
            self.assertEqual(restored.configs, self.c.configs)
            data = json.loads(path.read_text(encoding='utf-8'))
            data['state']['temperature'] = 999
            path.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaises(ValueError):
                restored.load_config(path)
            self.assertEqual(restored.copy_config(), expected)


if __name__ == '__main__':
    unittest.main(verbosity=2)
