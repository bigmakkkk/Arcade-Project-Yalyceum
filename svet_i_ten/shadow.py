import arcade
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_SPEED
import enum


class FaceDirection(enum.Enum):
    LEFT = 0
    RIGHT = 1


class Shadow(arcade.Sprite):
    def __init__(self):
        super().__init__()

        self.scale = 1.0
        self.health = 100

        self.speed = PLAYER_SPEED

        self.idle_texture = arcade.load_texture("assets/sprites/shadow_idle.png")
        self.texture = self.idle_texture

        self.walk_textures = []
        for i in range(1, 7):
            texture = arcade.load_texture(f'assets/Animations/shadow_right/frame_{i}.png')
            self.walk_textures.append(texture)

        self.idle_texture_left = self.idle_texture.flip_horizontally()
        self.walk_textures_left = [texture.flip_horizontally() for texture in self.walk_textures]

        self.current_texture = 0
        self.texture_change_time = 0
        self.texture_change_delay = 0.1

        self.is_walking = False
        self.face_direction = FaceDirection.RIGHT

        self.center_x = SCREEN_WIDTH // 2
        self.center_y = SCREEN_HEIGHT // 2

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

        x, y = 0, 0
        if arcade.key.LEFT in keys_pressed:
            x -= self.speed * delta_time
        if arcade.key.RIGHT in keys_pressed:
            x += self.speed * delta_time
        # if arcade.key.UP in keys_pressed:
        #    y += self.speed * delta_time
        # if arcade.key.DOWN in keys_pressed:
        #    y -= self.speed * delta_time

        self.center_x += x
        self.center_y += y

        if x < 0:
            self.face_direction = FaceDirection.LEFT
        elif x > 0:
            self.face_direction = FaceDirection.RIGHT

        self.center_x = max(self.width / 2, min(SCREEN_WIDTH - self.width / 2, self.center_x))
        self.center_y = max(self.height / 2, min(SCREEN_HEIGHT - self.height / 2, self.center_y))

        self.is_walking = bool(x or y)