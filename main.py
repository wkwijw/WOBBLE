
__version__ = "1.0.0"

import json
import math
import os
import random
import struct
import wave

from kivy.app import App
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.core.text import Label as CoreLabel
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.uix.widget import Widget


VIRTUAL_W = 480
VIRTUAL_H = 800

PLAYER_W = 28
PLAYER_H = 38

GRAVITY = 1050.0
MOVE_SPEED = 255.0
JUMP_SPEED = 485.0


LEVELS = [
    {
        "name": "MOSSY MEADOW",
        "world": 1700,
        "start": (42, 660),
        "goal": 1630,

        "platforms": [
            (0, 710, 420, 90),
            (500, 710, 360, 90),
            (940, 710, 330, 90),
            (1350, 710, 350, 90),

            (190, 610, 145, 22),
            (575, 590, 145, 22),
            (790, 515, 155, 22),
            (1080, 600, 145, 22),
            (1430, 555, 150, 22),
        ],

        "coins": [
            (235, 570),
            (620, 550),
            (850, 475),
            (1125, 560),
            (1475, 515),
        ],

        "enemies": [
            (300, 674, 250, 390, 78),
            (650, 674, 590, 810, 92),
            (1130, 674, 1030, 1210, 100),
            (1510, 519, 1440, 1550, 68),
        ],
    },

    {
        "name": "CANDY CANYON",
        "world": 1850,
        "start": (42, 660),
        "goal": 1780,

        "platforms": [
            (0, 710, 300, 90),
            (380, 710, 300, 90),
            (770, 710, 310, 90),
            (1170, 710, 250, 90),
            (1510, 710, 340, 90),

            (130, 600, 125, 22),
            (440, 565, 130, 22),
            (660, 485, 145, 22),
            (900, 590, 130, 22),
            (1110, 515, 145, 22),
            (1350, 580, 130, 22),
            (1600, 520, 150, 22),
        ],

        "coins": [
            (170, 560),
            (480, 525),
            (710, 445),
            (945, 550),
            (1155, 475),
            (1390, 540),
            (1650, 480),
        ],

        "enemies": [
            (190, 674, 100, 260, 105),
            (520, 529, 450, 555, 78),
            (970, 554, 920, 1000, 110),
            (1260, 674, 1200, 1390, 115),
            (1670, 484, 1615, 1720, 95),
        ],
    },

    {
        "name": "FROSTY PEAKS",
        "world": 2000,
        "start": (42, 660),
        "goal": 1910,

        "platforms": [
            (0, 710, 260, 90),
            (350, 710, 270, 90),
            (710, 710, 250, 90),
            (1060, 710, 270, 90),
            (1430, 710, 260, 90),
            (1780, 710, 220, 90),

            (120, 590, 125, 22),
            (400, 535, 135, 22),
            (630, 455, 125, 22),
            (830, 570, 130, 22),
            (1110, 505, 140, 22),
            (1370, 570, 120, 22),
            (1570, 465, 130, 22),
            (1790, 560, 120, 22),
        ],

        "coins": [
            (155, 550),
            (435, 495),
            (665, 415),
            (870, 530),
            (1155, 465),
            (1405, 530),
            (1610, 425),
            (1820, 520),
        ],

        "enemies": [
            (175, 554, 130, 225, 110),
            (480, 499, 420, 520, 100),
            (900, 534, 850, 930, 125),
            (1200, 469, 1130, 1230, 110),
            (1510, 674, 1470, 1640, 125),
            (1840, 524, 1800, 1880, 95),
        ],
    },

    {
        "name": "SHADOW FOREST",
        "world": 2150,
        "start": (42, 660),
        "goal": 2070,

        "platforms": [
            (0, 710, 260, 90),
            (350, 710, 250, 90),
            (690, 710, 250, 90),
            (1030, 710, 250, 90),
            (1370, 710, 260, 90),
            (1720, 710, 430, 90),

            (105, 580, 125, 22),
            (400, 505, 130, 22),
            (620, 585, 115, 22),
            (800, 465, 135, 22),
            (1080, 565, 125, 22),
            (1300, 475, 140, 22),
            (1510, 575, 115, 22),
            (1760, 490, 135, 22),
            (1950, 585, 120, 22),
        ],

        "coins": [
            (140, 540),
            (440, 465),
            (655, 545),
            (845, 425),
            (1120, 525),
            (1350, 435),
            (1540, 535),
            (1805, 450),
            (1990, 545),
        ],

        "enemies": [
            (180, 674, 120, 220, 120),
            (470, 469, 420, 510, 115),
            (740, 674, 710, 900, 135),
            (885, 429, 825, 915, 120),
            (1170, 529, 1100, 1190, 130),
            (1450, 674, 1390, 1590, 145),
            (1820, 454, 1780, 1870, 120),
            (2010, 549, 1970, 2050, 115),
        ],
    },

    {
        "name": "THE LAST KINGDOM",
        "world": 2300,
        "start": (42, 660),
        "goal": 2220,

        "platforms": [
            (0, 710, 250, 90),
            (340, 710, 220, 90),
            (650, 710, 230, 90),
            (980, 710, 230, 90),
            (1310, 710, 230, 90),
            (1640, 710, 240, 90),
            (1980, 710, 320, 90),

            (105, 585, 115, 22),
            (360, 500, 125, 22),
            (565, 585, 115, 22),
            (730, 460, 125, 22),
            (900, 560, 115, 22),
            (1070, 445, 125, 22),
            (1240, 570, 115, 22),
            (1400, 465, 125, 22),
            (1580, 560, 115, 22),
            (1760, 455, 125, 22),
            (1940, 565, 115, 22),
            (2110, 485, 125, 22),
        ],

        "coins": [
            (140, 545),
            (400, 460),
            (600, 545),
            (770, 420),
            (940, 520),
            (1110, 405),
            (1280, 530),
            (1440, 425),
            (1620, 520),
            (1800, 415),
            (1980, 525),
            (2150, 445),
        ],

        "enemies": [
            (170, 674, 120, 220, 130),
            (430, 464, 380, 480, 125),
            (740, 424, 700, 820, 135),
            (1030, 674, 1000, 1170, 145),
            (1110, 409, 1080, 1170, 135),
            (1470, 429, 1420, 1500, 140),
            (1710, 674, 1660, 1840, 155),
            (1820, 419, 1780, 1860, 140),
            (2160, 449, 2120, 2210, 130),
        ],
    },
]


class WobbleGame(Widget):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.mode = "menu"
        self.level_index = 0
        self.level = None

        self.player = {
            "x": 42.0,
            "y": 660.0,
            "vx": 0.0,
            "vy": 0.0,
        }

        self.camera_x = 0.0
        self.world_width = 1700

        self.platforms = []
        self.coins = []
        self.enemies = []
        self.particles = []

        self.controls = set()
        self.ui_buttons = {}

        self.anim_time = 0.0
        self.facing = 1
        self.grounded = False
        self.invulnerable = 0.0

        self.hearts = 3
        self.coin_count = 0
        self.score = 0

        self.checkpoint_x = 42.0
        self.sound_on = True

        self.sounds = {}
        self.text_cache = {}

        self.stars = [
            (
                random.Random(i).randint(0, 480),
                random.Random(i + 500).randint(20, 520),
                random.Random(i + 900).choice([1, 2, 3])
            )
            for i in range(38)
        ]

        self.save_file = os.path.join(
            App.get_running_app().user_data_dir,
            "wobble_save.json"
        )

        self.progress = {
            "unlocked": 1,
            "best": [0] * len(LEVELS)
        }

        self.load_progress()
        self.prepare_sounds()

        self._last_size = (0, 0)

        Clock.schedule_interval(self.update, 1.0 / 60.0)

        Window.bind(
            on_key_down=self.on_key_down,
            on_key_up=self.on_key_up
        )

    # ============================================================
    # SAVE SYSTEM
    # ============================================================

    def load_progress(self):

        try:
            with open(self.save_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            unlocked = int(data.get("unlocked", 1))
            best = data.get("best", [])

            self.progress["unlocked"] = max(
                1, min(len(LEVELS), unlocked)
            )

            self.progress["best"] = [
                int(best[i]) if i < len(best) else 0
                for i in range(len(LEVELS))
            ]

        except (OSError, ValueError, TypeError, json.JSONDecodeError):
            pass

    def save_progress(self):

        try:
            os.makedirs(
                os.path.dirname(self.save_file),
                exist_ok=True
            )

            with open(self.save_file, "w", encoding="utf-8") as file:
                json.dump(self.progress, file)

        except OSError:
            pass

    # ============================================================
    # GENERATED SOUND EFFECTS
    # ============================================================

    @staticmethod
    def make_wav(path, start_hz, end_hz, duration, volume=0.22):

        sample_rate = 22050
        total = max(1, int(sample_rate * duration))

        frames = bytearray()

        for index in range(total):

            progress = index / total

            frequency = (
                start_hz +
                (end_hz - start_hz) * progress
            )

            envelope = min(
                1.0,
                index / max(1, sample_rate * 0.018),
                (total - index) / max(1, sample_rate * 0.055)
            )

            sample = math.sin(
                2.0 * math.pi * frequency * index / sample_rate
            )

            value = int(
                32767 * volume * max(0.0, envelope) * sample
            )

            frames.extend(struct.pack("<h", value))

        with wave.open(path, "wb") as audio:

            audio.setnchannels(1)
            audio.setsampwidth(2)
            audio.setframerate(sample_rate)

            audio.writeframes(frames)

    def prepare_sounds(self):

        sound_dir = os.path.join(
            App.get_running_app().user_data_dir,
            "wobble_audio"
        )

        try:
            os.makedirs(sound_dir, exist_ok=True)

            tones = {
                "jump": (520, 760, 0.12),
                "coin": (720, 1120, 0.13),
                "hurt": (240, 90, 0.20),
                "stomp": (180, 420, 0.12),
                "win": (500, 1050, 0.42),
                "tap": (420, 560, 0.07),
            }

            for name, (start, end, duration) in tones.items():

                path = os.path.join(
                    sound_dir,
                    name + ".wav"
                )

                if not os.path.exists(path):
                    self.make_wav(
                        path,
                        start,
                        end,
                        duration
                    )

                try:
                    sound = SoundLoader.load(path)

                    if sound:
                        sound.volume = 0.45
                        self.sounds[name] = sound

                except Exception:
                    pass

        except OSError:
            pass

    def play_sound(self, name):

        if not self.sound_on:
            return

        sound = self.sounds.get(name)

        if sound:

            try:
                sound.stop()
                sound.play()

            except Exception:
                pass

    # ============================================================
    # LEVEL SYSTEM
    # ============================================================

    def load_level(self, index):

        index = max(0, min(len(LEVELS) - 1, index))

        self.level_index = index
        self.level = LEVELS[index]

        self.world_width = self.level["world"]

        self.platforms = list(
            self.level["platforms"]
        )

        self.coins = [
            {
                "x": float(x),
                "y": float(y),
                "taken": False
            }
            for x, y in self.level["coins"]
        ]

        self.enemies = [

            {
                "x": float(x),
                "y": float(y),
                "left": float(left),
                "right": float(right),
                "speed": float(speed),
                "direction": 1,
                "alive": True,
                "phase": random.random() * 6.0,
            }

            for x, y, left, right, speed
            in self.level["enemies"]
        ]

        self.player = {
            "x": float(self.level["start"][0]),
            "y": float(self.level["start"][1]),
            "vx": 0.0,
            "vy": 0.0,
        }

        self.camera_x = 0.0

        self.checkpoint_x = float(
            self.level["start"][0]
        )

        self.hearts = 3
        self.coin_count = 0
        self.score = 0

        self.grounded = False
        self.invulnerable = 0.0

        self.particles = []
        self.controls.clear()

        self.mode = "game"

        self.play_sound("tap")

    def jump(self):

        if self.mode == "game" and self.grounded:

            self.player["vy"] = -JUMP_SPEED

            self.grounded = False

            self.spawn_particles(
                self.player["x"] + PLAYER_W / 2,
                self.player["y"] + PLAYER_H,
                7,
                (0.65, 0.86, 0.56, 1)
            )

            self.play_sound("jump")

    def damage_player(self):

        if self.invulnerable > 0 or self.mode != "game":
            return

        self.hearts -= 1
        self.invulnerable = 1.25

        self.player["x"] = self.checkpoint_x
        self.player["y"] = 640.0

        self.player["vx"] = 0.0
        self.player["vy"] = -170.0

        self.camera_x = max(
            0.0,
            self.checkpoint_x - 150.0
        )

        self.play_sound("hurt")

        self.spawn_particles(
            self.player["x"] + PLAYER_W / 2,
            self.player["y"] + PLAYER_H / 2,
            12,
            (1.0, 0.35, 0.35, 1)
        )

        if self.hearts <= 0:

            self.mode = "game_over"
            self.controls.clear()

    def finish_level(self):

        self.play_sound("win")

        self.progress["best"][self.level_index] = max(
            self.progress["best"][self.level_index],
            self.coin_count
        )

        self.progress["unlocked"] = max(
            self.progress["unlocked"],
            min(len(LEVELS), self.level_index + 2)
        )

        self.save_progress()

        self.mode = "complete"
        self.controls.clear()

    # ============================================================
    # PARTICLES
    # ============================================================

    def spawn_particles(self, x, y, amount, color):

        for _ in range(amount):

            self.particles.append({
                "x": x,
                "y": y,
                "vx": random.uniform(-85, 85),
                "vy": random.uniform(-160, 20),
                "life": random.uniform(0.25, 0.55),
                "max_life": 0.55,
                "color": color,
            })

    def update_particles(self, dt):

        for particle in self.particles[:]:

            particle["life"] -= dt

            particle["x"] += particle["vx"] * dt
            particle["y"] += particle["vy"] * dt

            particle["vy"] += 360 * dt

            if particle["life"] <= 0:
                self.particles.remove(particle)

    # ============================================================
    # MAIN GAME LOOP
    # ============================================================

    def update(self, dt):

        dt = max(0.0, min(float(dt), 1.0 / 25.0))

        self.anim_time += dt

        if self.mode == "game":
            self.update_game(dt)

        self.update_particles(dt)

        if tuple(self.size) != self._last_size:

            self._last_size = tuple(self.size)
            self.text_cache.clear()

        self.draw_scene()

    def update_game(self, dt):

        if self.invulnerable > 0:

            self.invulnerable = max(
                0.0,
                self.invulnerable - dt
            )

        direction = 0

        if "left" in self.controls:
            direction -= 1

        if "right" in self.controls:
            direction += 1

        self.player["vx"] = direction * MOVE_SPEED

        if direction:
            self.facing = direction

        old_y = self.player["y"]
        old_bottom = old_y + PLAYER_H

        self.player["x"] += self.player["vx"] * dt

        self.player["x"] = max(
            0.0,
            min(
                self.world_width - PLAYER_W,
                self.player["x"]
            )
        )

        self.player["vy"] += GRAVITY * dt

        next_y = (
            self.player["y"] +
            self.player["vy"] * dt
        )

        self.grounded = False

        # Platform collision.
        if self.player["vy"] >= 0:

            player_left = self.player["x"] + 3
            player_right = self.player["x"] + PLAYER_W - 3

            for px, py, pw, ph in self.platforms:

                horizontal_overlap = (
                    player_right > px and
                    player_left < px + pw
                )

                crossed_top = (
                    old_bottom <= py + 3 and
                    next_y + PLAYER_H >= py
                )

                if horizontal_overlap and crossed_top:

                    next_y = py - PLAYER_H

                    self.player["vy"] = 0.0
                    self.grounded = True

                    break

        self.player["y"] = next_y

        # Camera follows the character.
        target_camera = max(
            0.0,
            min(
                self.world_width - VIRTUAL_W,
                self.player["x"] - 175.0
            )
        )

        self.camera_x += (
            (target_camera - self.camera_x) *
            min(1.0, dt * 7.0)
        )

        # Enemy movement and collision.
        for enemy in self.enemies:

            if not enemy["alive"]:
                continue

            enemy["x"] += (
                enemy["speed"] *
                enemy["direction"] *
                dt
            )

            if enemy["x"] < enemy["left"]:

                enemy["x"] = enemy["left"]
                enemy["direction"] = 1

            elif enemy["x"] > enemy["right"]:

                enemy["x"] = enemy["right"]
                enemy["direction"] = -1

            enemy["phase"] += dt * 7.0

            px = self.player["x"] + 3
            py = self.player["y"] + 3

            collision = (
                px < enemy["x"] + 27 and
                px + PLAYER_W - 6 > enemy["x"] and
                py < enemy["y"] + 25 and
                py + PLAYER_H - 6 > enemy["y"]
            )

            if collision:

                if (
                    self.player["vy"] > 80 and
                    old_bottom <= enemy["y"] + 17
                ):

                    enemy["alive"] = False

                    self.player["vy"] = -300.0
                    self.grounded = False

                    self.score += 100

                    self.spawn_particles(
                        enemy["x"] + 13,
                        enemy["y"] + 12,
                        12,
                        (0.55, 0.95, 0.48, 1)
                    )

                    self.play_sound("stomp")

                else:
                    self.damage_player()

        # Collect coins.
        for coin in self.coins:

            if coin["taken"]:
                continue

            cx = coin["x"] + 8
            cy = coin["y"] + 8

            touching = (
                self.player["x"] < cx + 13 and
                self.player["x"] + PLAYER_W > cx - 13 and
                self.player["y"] < cy + 13 and
             