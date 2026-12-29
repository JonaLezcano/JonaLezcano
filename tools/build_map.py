#!/usr/bin/env python3
"""Genera src/map.model.json (el mapa de la maqueta). Uso: python3 tools/build_map.py"""
import json
from pathlib import Path

def part(name, size, pos, color, material="SmoothPlastic", cls="Part", **props):
    p = {
        "Anchored": True,
        "Size": list(size),
        "CFrame": [*pos, 1, 0, 0, 0, 1, 0, 0, 0, 1],
        "Color": [c / 255 for c in color],
        "Material": material,
        "TopSurface": "Smooth",
        "BottomSurface": "Smooth",
    }
    p.update(props)
    return {"name": name, "className": cls, "properties": p}

def folder(name, children):
    return {"name": name, "className": "Folder", "children": children}

GHOST = {"CanCollide": False, "CanQuery": False, "CanTouch": False}

ground = [part("Piso", (240, 2, 240), (0, -1, 0), (90, 140, 80), "Grass")]
for i, x in enumerate((-60, 20)):
    ground.append(part(f"CalleNS{i}", (16, 0.2, 240), (x, 0.1, 0), (50, 50, 55), "Asphalt", **GHOST))
for i, z in enumerate((-45, 20, 65)):
    ground.append(part(f"CalleEO{i}", (240, 0.2, 14), (0, 0.12, z), (50, 50, 55), "Asphalt", **GHOST))

walls = [
    part("BordeN", (240, 20, 2), (0, 10, -121), (120, 120, 130), "Concrete"),
    part("BordeS", (240, 20, 2), (0, 10, 121), (120, 120, 130), "Concrete"),
    part("BordeE", (2, 20, 240), (121, 10, 0), (120, 120, 130), "Concrete"),
    part("BordeO", (2, 20, 240), (-121, 10, 0), (120, 120, 130), "Concrete"),
]

def shop(name, x, z, color):
    """Local abierto hacia el sur (+Z)."""
    return folder(name, [
        part("Fondo", (26, 14, 1), (x, 7, z - 10), color, "Brick"),
        part("Izq", (1, 14, 20), (x - 13, 7, z), color, "Brick"),
        part("Der", (1, 14, 20), (x + 13, 7, z), color, "Brick"),
        part("Techo", (28, 1, 22), (x, 14.5, z), (60, 60, 65)),
        part("Mostrador", (10, 3, 2), (x, 1.5, z - 4), (110, 70, 40), "Wood"),
    ])

SHOPS = {"Kiosco": (-30, 40, (220, 120, 60)), "Joyeria": (60, -10, (140, 80, 180)), "Banco": (-20, -82, (200, 200, 190))}
shops = [shop("Local" + n, x, z, c) for n, (x, z, c) in SHOPS.items()]
targets = [part(n, (8, 0.3, 6), (x, 0.3, z + 2), (255, 200, 40), "Neon", **GHOST) for n, (x, z, _) in SHOPS.items()]

blocks = []
for i, (x, z, w, h, d) in enumerate([
    (-95, -85, 30, 26, 34), (-95, -12, 30, 18, 30), (-95, 42, 30, 22, 22),
    (-30, -15, 26, 30, 30), (-28, -62, 20, 12, 8), (58, -82, 24, 20, 30),
    (62, 42, 34, 24, 24), (98, -10, 24, 34, 30), (-95, 95, 30, 16, 30),
    (90, 95, 34, 20, 30),
]):
    shade = 90 + (i * 37) % 110
    blocks.append(part(f"Edificio{i}", (w, h, d), (x, h / 2, z), (shade, shade, min(shade + 30, 255)), "Concrete"))

for i, (x, z) in enumerate([(5, 40), (38, 5), (-42, -30), (5, -58), (40, -30), (-75, 0), (35, 52)]):
    blocks.append(part(f"Caja{i}", (6, 4, 6), (x, 2, z), (150, 105, 55), "WoodPlanks"))

# Guarida al sur, comisaría al noreste.
hideout = [
    part("GuaridaPiso", (40, 0.3, 28), (-20, 0.3, 96), (40, 200, 90), "Neon", **GHOST),
    part("GuaridaFondo", (40, 14, 1), (-20, 7, 111), (70, 50, 40), "Wood"),
]
police = [
    part("Comisaria", (34, 18, 14), (95, 9, -108), (30, 60, 160), "Brick"),
    part("Baliza", (6, 2, 2), (95, 19, -108), (255, 40, 40), "Neon"),
]

children = [
    folder("Suelo", ground), folder("Bordes", walls), folder("Locales", shops),
    folder("Edificios", blocks), folder("Guarida", hideout), folder("Comisaria", police),
    folder("Targets", targets),
    part("HideoutZone", (40, 14, 28), (-20, 7, 96), (40, 200, 90), Transparency=1, **GHOST),
    part("PoliceSpawn", (4, 0.3, 4), (78, 0.3, -92), (30, 60, 160), Transparency=1, **GHOST),
    part("Inicio", (8, 1, 8), (-20, 0.5, 100), (40, 200, 90), cls="SpawnLocation"),
]

out = Path(__file__).resolve().parent.parent / "src" / "map.model.json"
out.write_text(json.dumps({"className": "Folder", "children": children}, indent=1, ensure_ascii=False) + "\n")
