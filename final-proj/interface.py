import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from copy import deepcopy
from PIL import Image, ImageTk


class SmartRoomApp:

    def __init__(self, room=None):
        self.room = room
        self.saved_config = None
        self.assets = Path(__file__).resolve().parent / 'assets'
        self.images = {}
        self.timer = None
        self.started = False
        self.root = tk.Tk()
        self.root.title('SMART ROOM')
        self.root.configure(bg='#20252f')
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = min(1050, screen_width - 60)
        window_height = min(760, screen_height - 140)
        self.scale = min((window_width - 40) / 1114, (window_height - 245) / 666, 1.0)
        self.canvas_width = int(1114 * self.scale)
        self.canvas_height = int(666 * self.scale)
        x = (screen_width - window_width) // 2
        y = max(30, (screen_height - window_height) // 2 - 20)
        self.root.geometry(f'{window_width}x{window_height}+{x}+{y}')
        self.root.resizable(False, False)
        self.root.protocol('WM_DELETE_WINDOW', self.close)
        self.family = tk.StringVar(value='Basic')
        self.status = tk.StringVar(value='Подключение комнаты')
        self.last_family = None
        self.create_controls()
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg='#302b29', highlightthickness=0)
        self.canvas.pack(pady=5)
        self.canvas.bind('<Button-1>', self.on_click)
        self.indicators = tk.StringVar(value='Свет: —    Температура: —    Замок: —')
        tk.Label(self.root, textvariable=self.indicators, bg='#20252f', fg='white', font=('Arial', 12, 'bold')).pack(pady=4)
        tk.Label(self.root, textvariable=self.status, bg='#20252f', fg='white').pack()
        tk.Label(self.root, text='Журнал событий', bg='#20252f', fg='white', font=('Arial', 11, 'bold')).pack(pady=3)
        self.log = tk.Text(self.root, height=4, bg='#303744', fg='white', state='disabled')
        self.log.pack(fill='both', expand=True, padx=30, pady=(3, 10))
        self.draw_room({})
        if room is not None:
            self.safe_refresh()

    def create_controls(self):
        panel = tk.Frame(self.root, bg='#20252f')
        panel.pack(pady=8)
        ttk.Combobox(panel, textvariable=self.family, values=('Basic', 'Secure'), state='readonly', width=9).pack(side='left', padx=5)
        for text, command in [('Создать', self.rebuild), ('Копировать', self.copy_config), ('Применить', self.apply_config), ('Сохранить', self.save_config), ('Загрузить', self.load_config)]:
            ttk.Button(panel, text=text, command=command).pack(side='left', padx=5)
        extra = tk.Frame(self.root, bg='#20252f')
        extra.pack(pady=(0, 3))
        for name, method, arg in [('Рабочий', 'apply_config', 'Рабочий'), ('Релакс', 'apply_config', 'Релакс'), ('RGB', 'toggle_device', 'RGB Подсветка'), ('Шторы', 'toggle_device', 'Электронные шторы')]:
            ttk.Button(extra, text=name, command=lambda m=method, a=arg: self.execute(m, a)).pack(side='left', padx=5)

    def scaled(self, *coordinates):
        return tuple(round(value * self.scale) for value in coordinates)

    def load_image(self, name):
        if name not in self.images:
            try:
                with Image.open(self.assets / name) as source:
                    image = source.convert('RGBA')
                width = max(1, round(image.width * self.scale))
                height = max(1, round(image.height * self.scale))
                image = image.resize((width, height), Image.Resampling.NEAREST)
                self.images[name] = ImageTk.PhotoImage(image)
            except (tk.TclError, OSError):
                self.images[name] = None
        return self.images[name]

    def draw_room(self, state):
        self.canvas.delete('all')
        background = self.load_image('room_background.png')
        if state.get('light_on') is False and not self.load_image('light_off.png'):
            background = self.load_image('room_dark.png') or background
        if background:
            self.canvas.create_image(0, 0, image=background, anchor='nw')
        else:
            self.canvas.create_rectangle(*self.scaled(0, 0, 1114, 500), fill='#bca995')
            self.canvas.create_rectangle(*self.scaled(0, 500, 1114, 666), fill='#98724f')
            self.canvas.create_rectangle(*self.scaled(865, 235, 1065, 590), fill='#795138')
            self.canvas.create_text(*self.scaled(965, 410), text='Дверь', fill='white')
        for key, on, off, bounds, colors, label in [('light_on', 'light_on.png', 'light_off.png', (472, 1, 672, 173), ('#ffe6a0', '#555555'), 'Лампа'),
                ('climate_on', 'climate_on.png', 'climate_off.png', (747, 88, 1037, 224), ('#8ed8ff', '#dddddd'), 'Кондиционер'),
                ('door_locked', 'lock_locked.png', 'lock_unlocked.png', (816, 366, 860, 441), ('#e06b5e', '#42bc75'), 'Замок')]:
            value = state.get(key)
            if value is None and background:
                continue
            image = self.load_image(on if value else off) if value is not None else None
            x, y, x2, y2 = bounds
            if image:
                self.canvas.create_image(*self.scaled(x, y), image=image, anchor='nw')
            elif background:
                # Screenshot-derived scene: use compact state overlays if original sprites are absent.
                if key == 'light_on':
                    if not value:
                        self.canvas.create_rectangle(*self.scaled(527, 161, 625, 183), fill='#252a33', outline='')
                        self.canvas.create_text(*self.scaled(576, 172), text='СВЕТ ВЫКЛ', fill='#eeeeee', font=('Arial', max(7, round(11*self.scale)), 'bold'))
                elif key == 'climate_on':
                    self.canvas.create_rectangle(*self.scaled(969, 112, 1017, 146), fill='#15252f', outline='')
                    temp = state.get('temperature', 22)
                    display = f'{temp:g}°' if value else 'OFF'
                    self.canvas.create_text(*self.scaled(993, 129), text=display, fill='#a4e7ff', font=('Arial', max(8, round(17*self.scale)), 'bold'))
                else:
                    self.canvas.create_rectangle(*self.scaled(828, 383, 852, 410), fill='#151e22', outline='')
                    self.canvas.create_oval(*self.scaled(832, 387, 848, 403), fill='#e06b5e' if value else '#42bc75', outline='')
            else:
                self.canvas.create_rectangle(*self.scaled(*bounds), fill=colors[0] if value else colors[1])
                self.canvas.create_text(*self.scaled((x + x2) / 2, (y + y2) / 2), text=label, fill='black')
        if state.get('devices', {}).get('RGB Подсветка'):
            self.canvas.create_line(*self.scaled(104, 645, 1000, 645), fill='#bc72ff', width=max(2, round(5*self.scale)))
        if state.get('devices', {}).get('Электронные шторы'):
            self.canvas.create_rectangle(*self.scaled(125, 145, 426, 406), fill='#514b53', outline='#29242c', width=2)
            for y in range(155, 406, 20):
                self.canvas.create_line(*self.scaled(126, y, 425, y), fill='#716775')

    def on_click(self, event):
        x = event.x / self.scale
        y = event.y / self.scale
        if 472 <= x <= 672 and 0 <= y <= 173:
            self.execute('toggle_light')
        elif 747 <= x <= 1037 and 88 <= y <= 224:
            self.climate_settings()
        elif 865 <= x <= 1065 and 235 <= y <= 590 or (816 <= x <= 860 and 366 <= y <= 441):
            self.door_settings()

    def execute(self, method, *args):
        if self.room is None:
            messagebox.showinfo('Smart Room', 'Интерфейс работает в режиме просмотра. Модуль Room пока не подключён.')
            return False, None
        try:
            result = getattr(self.room, method)(*args)
            if result is False:
                raise ValueError('Комната отклонила действие')
        except Exception as error:
            self.safe_refresh()
            messagebox.showerror('Ошибка', f'Не удалось выполнить действие: {error}')
            return False, None
        self.safe_refresh()
        return True, result

    def climate_settings(self):
        window = tk.Toplevel(self.root)
        window.title('Кондиционер')
        window.geometry('340x240')
        state = self.safe_state()
        tk.Label(window, text='Температура °C').pack(pady=10)
        temperature = tk.StringVar(value=str(state.get('target_temperature', state.get('temperature', 24))))
        tk.Spinbox(window, from_=16, to=30, textvariable=temperature).pack()
        tk.Label(window, text='Режим работы').pack(pady=10)
        mode = tk.StringVar(value=state.get('mode', 'off'))
        ttk.Combobox(window, textvariable=mode, values=('cooling', 'heating', 'auto', 'off'), state='readonly').pack()
        def apply():
            try:
                value = float(temperature.get())
            except ValueError:
                messagebox.showerror('Ошибка', 'Введите число', parent=window)
                return
            if self.execute('set_climate', value, mode.get())[0]:
                window.destroy()
        ttk.Button(window, text='Применить', command=apply).pack(pady=15)

    def door_settings(self):
        window = tk.Toplevel(self.root)
        window.title('Управление замком')
        window.geometry('340x230')
        tk.Label(window, text='Введите отпечаток (для Secure)').pack(pady=15)
        fingerprint = tk.Entry(window, show='*')
        fingerprint.pack()
        ttk.Button(window, text='Заблокировать', command=lambda: self.execute('lock_door')).pack(pady=10)
        ttk.Button(window, text='Разблокировать', command=lambda: self.execute('unlock_door', fingerprint.get())).pack(pady=10)

    def rebuild(self):
        if self.execute('rebuild', self.family.get())[0]:
            self.family.set(self.room.get_state()['family'])

    def copy_config(self):
        success, config = self.execute('copy_config')
        if success:
            try:
                self.saved_config = deepcopy(config)
                messagebox.showinfo('Smart Room', 'Конфигурация скопирована')
            except Exception as error:
                messagebox.showerror('Ошибка', f'Не удалось скопировать: {error}')

    def apply_config(self):
        if self.saved_config is None:
            messagebox.showwarning('Smart Room', 'Сначала скопируйте конфигурацию')
            return
        try:
            config = deepcopy(self.saved_config)
        except Exception as error:
            messagebox.showerror('Ошибка', f'Не удалось подготовить копию: {error}')
            return
        self.execute('apply_config', config)

    def save_config(self):
        path = filedialog.asksaveasfilename(defaultextension='.json', filetypes=[('JSON', '*.json')])
        if path:
            self.execute('save_config', path)

    def load_config(self):
        path = filedialog.askopenfilename(filetypes=[('JSON', '*.json')])
        if path:
            self.execute('load_config', path)

    def safe_state(self):
        if self.room is None:
            return {}
        try:
            return self.room.get_state()
        except Exception as error:
            self.status.set(f'Ошибка чтения состояния: {error}')
            return {}

    def refresh(self):
        state = self.room.get_state()
        self.draw_room(state)
        def flag(key, yes, no):
            value = state.get(key)
            return '—' if value is None else yes if value else no
        light = flag('light_on', 'Включён', 'Выключен')
        climate = flag('climate_on', 'Включён', 'Выключен')
        lock = flag('door_locked', 'Заблокирован', 'Разблокирован')
        temperature = state.get('temperature', '—')
        target = state.get('target_temperature', '—')
        fmt = lambda v: f'{v:g}' if isinstance(v, (int, float)) else str(v)
        self.indicators.set(f'Свет: {light}    Климат: {climate}    Темп.: {fmt(temperature)} → {fmt(target)} °C    Замок: {lock}')
        family = state.get('family', '—')
        if family != self.last_family:
            self.family.set(family)
            self.last_family = family
        devices = state.get('devices', {})
        rgb = 'вкл.' if devices.get('RGB Подсветка') else 'выкл.'
        curtains = 'закрыты' if devices.get('Электронные шторы') else 'открыты'
        self.status.set(f"Комната: {family}    Режим: {state.get('mode', '—')}    RGB: {rgb}    Шторы: {curtains}")
        events = state.get('journal', state.get('log', []))
        if isinstance(events, str):
            events = events.splitlines()
        self.log.configure(state='normal')
        self.log.delete('1.0', 'end')
        self.log.insert('end', '\n'.join(map(str, events or [])))
        self.log.see('end')
        self.log.configure(state='disabled')

    def safe_refresh(self):
        try:
            self.refresh()
        except Exception as error:
            self.status.set(f'Ошибка обновления интерфейса: {error}')

    def update_simulation(self):
        self.timer = None
        try:
            self.room.update_simulation()
            self.refresh()
        except Exception as error:
            self.status.set(f'Ошибка симуляции: {error}')
        finally:
            self.timer = self.root.after(1000, self.update_simulation)

    def close(self):
        if self.timer is not None:
            self.root.after_cancel(self.timer)
        self.root.destroy()

    def run(self):
        if self.room is not None and not self.started:
            self.started = True
            self.update_simulation()
        self.root.mainloop()

if __name__ == '__main__':
    from full_code import Room, SmartRoomController
    SmartRoomApp(SmartRoomController(Room())).run()
