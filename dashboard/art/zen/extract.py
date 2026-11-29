#!/usr/bin/env python3
"""Ріже референс користувача (source-ref.png, 1448x1086 = 800x600 x1.81) на арт-шари.

plate.png — 1448x1086, усе біле, крім арту, що не рухається: гілка сакури
            (верх-ліво), мазок біля «Найближчі події», гори + сонце + пагода.
brush.png — мазок-розділювач лівої колонки: окремо, бо колонку зсунуто вгору
            після прибирання слова «Листопад».

Фон референсу ~253 з шумом → підтягуємо рівні, щоб папір був чисто білим
(на e-ink 253 і 255 — той самий рівень, але шум дав би сміття після дизеру).
Межі вирізів виміряні по пікселях (2026-11-29): над y=996 при x<1005 арту
нема — там лише плашка «сьогодні»; праворуч від x=1005 нижче y=760 — лише арт.
Запуск: python3 extract.py (з цієї папки).
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
src = Image.open(HERE / "source-ref.png").convert("L")
src = src.point(lambda v: min(255, round(v * 255 / 246)))

KEEP = [
    (0, 0, 545, 180),        # гілка сакури
    (1005, 100, 1400, 140),  # мазок біля заголовка подій
    (0, 996, 1448, 1086),    # смуга гір під тижнем
    (1005, 760, 1448, 1086), # сонце, пагода, пагорб
]
plate = Image.new("L", src.size, 255)
for box in KEEP:
    plate.paste(src.crop(box), box[:2])
plate.save(HERE / "plate.png", optimize=True)

src.crop((45, 538, 590, 576)).save(HERE / "brush.png", optimize=True)
print("plate.png", plate.size, "| brush.png", (590 - 45, 576 - 538))
