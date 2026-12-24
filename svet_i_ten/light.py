import enum
import arcade
from settings import SCREEN_W, SCREEN_H, PLAYER_SPEED, SPRITES_DIR, ASSETS_DIR


class FaceDirection(enum.Enum):
    LEFT = 0
    RIGHT = 1


class Light(arcade.Sprite):
    def __init__(self, x=None, y=None):
        super().__init__()

        self.scale = 2.75
        self.health = 100
        self.speed = PLAYER_SPEED

        idle_path = SPRITES_DIR / "light_idle.png"
        self.idle_texture = arcade.load_texture(idle_path)
        self.texture = self.idle_texture

        self.walk_textures = []
        walk_dir = ASSETS_DIR / 'Animations' / 'light_right'
        for i in range(1, 7):
            path = walk_dir / f"frame_{i}.png"
            texture = arcade.load_texture(str(path))
            self.walk_textures.append(texture)

        self.idle_texture_left = self.idle_texture.flip_horizontally()
        self.walk_textures_left = [texture.flip_horizontally() for texture in self.walk_textures]

        self.current_texture = 0
        self.texture_change_time = 0
        self.texture_change_delay = 0.1

        self.is_walking = False
        self.face_direction = FaceDirection.RIGHT

        self.center_x = x
        self.center_y = y

    def update_animation(self, delta_time):
        if self.is_walking:
            self.texture_change_time += delta_time
            if self.texture_change_time >= self.texture_change_delay:
                self.texture_change_time = 0
                self.current_texture += 1
                if self.current_texture >= len(self.walk_textures):
                    self.current_texture = 0
                if self.face_direction == FaceDirection.RIGHT:
                    self.texture = self.walk_textures[self.current_texture]
                else:
                    self.texture = self.walk_textures_left[self.current_texture]
        else:
            if self.face_direction == FaceDirection.RIGHT:
                self.texture = self.idle_texture
            else:
                self.texture = self.idle_texture_left

    def update(self, delta_time, keys_pressed):

        dx, dy = 0, 0
        if arcade.key.A in keys_pressed:
            dx -= self.speed * delta_time
        if arcade.key.D in keys_pressed:
            dx += self.speed * delta_time
        # if arcade.key.W in keys_pressed:
        #    dy += self.speed * delta_time
        # if arcade.key.S in keys_pressed:
        #    dy -= self.speed * delta_time

        self.center_x += dx
        self.center_y += dy

        if dx < 0:
            self.face_direction = FaceDirection.LEFT
        elif dx > 0:
            self.face_direction = FaceDirection.RIGHT

        self.center_x = max(self.width / 2, min(SCREEN_W - self.width / 2, self.center_x))
        self.center_y = max(self.height / 2, min(SCREEN_H - self.height / 2, self.center_y))

        self.is_walking = bool(dx or dy)