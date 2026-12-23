import arcade
from settings import LEVELS_DIR, SPRITES_DIR, ASSETS_DIR, TILE_SCALING


class LevelData:
    def __init__(self):
        self.tile_map = None
        self.scene = None
        self.walls = None
        self.floor = None
        self.stairs = None

        self.player1 = None
        self.player2 = None
        self.coin_sprites = []
        self.enemy_sprites = []
        self.door_sprites = []
        self.switch_p1_sprites = []
        self.switch_p2_sprites = []
        self.light_zone_sprites = []
        self.dark_zone_sprites = []
        self.exit_sprite = None

def _center(obj):
    x = getattr(obj, 'center_x', obj.x + obj.width / 2)
    y = getattr(obj, 'center_y', obj.y + obj.height / 2)
    return x, y

def load_level(level_number):
    data = LevelData()

    map_path = LEVELS_DIR / f"level{level_number}.json"
    layer_options = {'Walls': {'use_spatial_hash': True}}
    data.tile_map = arcade.load_tilemap(str(map_path), scaling=TILE_SCALING, layer_options=layer_options)
    data.scene = arcade.Scene.from_tilemap(data.tile_map)

    data.walls = data.tile_map.sprite_lists.get('Walls')
    data.floor = data.tile_map.sprite_lists.get('Floor')
    data.stairs = data.tile_map.sprite_lists.get('Stairs')

    objs = data.tile_map.object_lists

    def first(name):
        lst = objs.get(name, [])
        return lst[0] if lst else None

    if first('Start_P1'):
        x, y = _center(first('Start_P1'))
        data.player1 = arcade.Sprite((SPRITES_DIR / 'light_idle.png'), scale=1.0)
        data.player1.center_x, data.player1.center_y = x, y

    if first('Start_P2'):
        x, y = _center(first('Start_P2'))
        data.player2 = arcade.Sprite(str(SPRITES_DIR / 'shadow_idle.png'), scale=1.0)
        data.player2.center_x, data.player2.center_y = x, y

    if first('Exit'):
        x, y = _center(first('Exit'))
        data.exit_sprite = arcade.Sprite(str(SPRITES_DIR / 'exit_portal.png'), scale=1.0)
        data.exit_sprite.center_x, data.exit_sprite.center_y = x, y

    for obj in objs.get('Coins', []):
        x, y = _center(obj)
        s = arcade.Sprite(str(SPRITES_DIR / 'coin.png'), scale=1.0)
        s.center_x, s.center_y = x, y
        data.coin_sprites.append(s)

    for obj in objs.get('Enemies', []):
        x, y = _center(obj)
        props = {p.name: p.value for p in getattr(obj, 'properties', [])}
        etype = props.get('type', 'enemy')
        if etype == 'ghost':
            tex = 'enemy_ghost_idle.png'
        elif etype == 'spider':
            tex = 'spider_idle.png'
        else:
            tex = 'enemy_idle.png'
        s = arcade.Sprite(str(SPRITES_DIR / tex), scale=1.0)
        s.center_x, s.center_y = x, y
        data.enemy_sprites.append(s)

    door_closed = arcade.load_texture(str(SPRITES_DIR / "door_closed.png"))
    door_open = arcade.load_texture(str(SPRITES_DIR / "door_open.png"))

    for obj in objs.get("Doors", []):
        x, y = _center(obj)
        s = arcade.Sprite(str(SPRITES_DIR / "door.png"), scale=1.0)
        s.textures = [door_closed, door_open]  # 0 = closed, 1 = open
        s.cur_texture = 0
        s.is_open = False
        s.center_x, s.center_y = x, y
        data.door_sprites.append(s)

    for obj in objs.get("Switches_P1", []):
        x, y = _center(obj)
        s = arcade.Sprite(str(SPRITES_DIR / "switch_light.png"), scale=1.0)
        s.center_x, s.center_y = x, y
        data.switch_p1_sprites.append(s)

    for obj in objs.get("Switches_P2", []):
        x, y = _center(obj)
        s = arcade.Sprite(str(SPRITES_DIR / "switch_shadow.png"), scale=1.0)
        s.center_x, s.center_y = x, y
        data.switch_p2_sprites.append(s)

    for obj in objs.get("LightZones", []):
        x, y = _center(obj)
        w = getattr(obj, "width", 32)
        h = getattr(obj, "height", 32)
        zone = arcade.SpriteSolidColor(int(w), int(h), arcade.color.GOLD)
        zone.alpha = 100  # полупрозрачный
        zone.center_x, zone.center_y = x, y
        data.light_zone_sprites.append(zone)

    for obj in objs.get("DarkZones", []):
        x, y = _center(obj)
        w = getattr(obj, "width", 32)
        h = getattr(obj, "height", 32)
        zone = arcade.SpriteSolidColor(int(w), int(h), arcade.color.DARK_PURPLE)
        zone.alpha = 100
        zone.center_x, zone.center_y = x, y
        data.dark_zone_sprites.append(zone)

    return data

