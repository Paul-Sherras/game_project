import sqlite3
from pathlib import Path

class DatabaseManager:
    def __init__(self, db_path="database/game.db"):
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.db_path = db_path
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def init_db(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tile_types (
                    tile_id INTEGER PRIMARY KEY,
                    tile_code TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    is_solid INTEGER NOT NULL CHECK (is_solid IN (0, 1)),
                    is_interactive INTEGER NOT NULL CHECK (is_interactive IN (0, 1)),
                    color_hex TEXT NOT NULL,
                    sprite_path TEXT
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS maps (
                    map_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    base_tile TEXT NOT NULL,
                    spawn_x INTEGER NOT NULL,
                    spawn_y INTEGER NOT NULL,
                    layout_text TEXT NOT NULL
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS map_transitions (
                    transition_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    from_map_id TEXT NOT NULL,
                    grid_x INTEGER NOT NULL,
                    grid_y INTEGER NOT NULL,
                    to_map_id TEXT NOT NULL,
                    target_x INTEGER NOT NULL,
                    target_y INTEGER NOT NULL,
                    UNIQUE(from_map_id, grid_x, grid_y),
                    FOREIGN KEY (from_map_id) REFERENCES maps(map_id),
                    FOREIGN KEY (to_map_id) REFERENCES maps(map_id)
                )
            """)

            starter_tiles = [
                (1, ".", "floor",  0, 0, "#282D32", "assets/sprites/floor.png"),
                (2, "W", "wall",   1, 0, "#5A6473", "assets/sprites/wall.png"),
                (3, "C", "chest",  1, 1, "#D2A028", "assets/sprites/chest.png"),
                (4, "D", "door",   0, 1, "#8B5A2B", "assets/sprites/door.png"),
                (5, "F", "fire",   0, 1, "#E6482E", "assets/sprites/fire.png"),
                (6, "E", "relic",  1, 1, "#38BDF8", "assets/sprites/relic.png"),
                (7, "G", "grass",  0, 0, "#1A2622", "assets/sprites/grass.png"),
                (8, "R", "roof",   1, 0, "#762A2A", "assets/sprites/roof.png"),
                (9, "T", "timber", 1, 0, "#B9AF9E", "assets/sprites/timber.png"),
            ]
            cursor.executemany("""
                INSERT OR IGNORE INTO tile_types 
                (tile_id, tile_code, name, is_solid, is_interactive, color_hex, sprite_path)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, starter_tiles)

            village_layout = "\n".join([
                "WWWWWWWWWWWWWWWWWWWWWWWWWWWWWW",
                "WGGGGGGGGGGGGGGGGGGGGGGGGGGGGW",
                "WGGGRRRRRRRGGGGGGGGGGGGGGGGGGW",
                "WGGGRRRRRRRGGGGGGGGRRRRRRGGGGW",
                "WGGGTTTTTTTGGGGGGGGRRRRRRGGGGW",
                "WGGGTTTDTTTGGGGGGGGTTTTTTGGGGW",
                "WGGGGGG.GGGGGGGGGGGTTDTTTGGGGW",
                "WGGGGGG.GGGGGGGGGGGGG.GGGGGGGW",
                "W......F.............F.......W",
                "W............................W",
                "WGGGGGG.GGGGGGGGGGGGGGGGGGGGGW",
                "WGGGGGG.GGGGGGGGGGGGGGGGGGGGGW",
                "WGGGGGG.GGGGGGGGRRRRRGGGGGGGGW",
                "WGGGGGG.GGGGGGGGTTTTTGGGGGGGGW",
                "WGGGGGG.GGGGGGGGGGGGGGGGGGGGGW",
                "WWWWWWWWWWWWWWWWWWWWWWWWWWWWWW",
            ])

            gasthaus_layout = "\n".join([
                "WWWWWWWWWWWWWWWW",
                "W.E..W.........W",
                "W....W..FF.....W",
                "WW.WWW.........W",
                "W.......C......W",
                "W..............W",
                "W..............W",
                "W..............W",
                "W..............W",
                "W..............W",
                "WWWWWWWDWWWWWWWW",
            ])

            cabin_layout = "\n".join([
                "WWWWWWWWWWWW",
                "W..C....E..W",
                "W..........W",
                "W....FF....W",
                "W..........W",
                "W..........W",
                "W..........W",
                "W..........W",
                "WWWWWDWWWWWW",
            ])

            maps_data = [
                ("village_square", "Hohenschwangau Village", "G", 14, 9, village_layout),
                ("gasthaus_interior", "Gasthaus Zum Schwan", ".", 7, 9, gasthaus_layout),
                ("cabin_interior", "Watchmaker's Cabin", ".", 5, 7, cabin_layout),
            ]
            cursor.executemany("""
                INSERT OR IGNORE INTO maps (map_id, name, base_tile, spawn_x, spawn_y, layout_text)
                VALUES (?, ?, ?, ?, ?, ?)
            """, maps_data)

            transitions_data = [
                ("village_square", 7, 5, "gasthaus_interior", 7, 9),
                ("gasthaus_interior", 7, 10, "village_square", 7, 6),
                ("village_square", 21, 6, "cabin_interior", 5, 7),
                ("cabin_interior", 5, 8, "village_square", 21, 7),
            ]
            cursor.executemany("""
                INSERT OR IGNORE INTO map_transitions 
                (from_map_id, grid_x, grid_y, to_map_id, target_x, target_y)
                VALUES (?, ?, ?, ?, ?, ?)
            """, transitions_data)

            conn.commit()

    def get_tile_types(self):
        with self.get_connection() as conn:
            rows = conn.execute("SELECT * FROM tile_types").fetchall()
            return {row["tile_code"]: dict(row) for row in rows}

    def get_map(self, map_id):
        with self.get_connection() as conn:
            row = conn.execute("SELECT * FROM maps WHERE map_id = ?", (map_id,)).fetchone()
            return dict(row) if row else None

    def get_transition(self, from_map_id, grid_x, grid_y):
        with self.get_connection() as conn:
            row = conn.execute("""
                SELECT to_map_id, target_x, target_y 
                FROM map_transitions 
                WHERE from_map_id = ? AND grid_x = ? AND grid_y = ?
            """, (from_map_id, grid_x, grid_y)).fetchone()
            return dict(row) if row else None
