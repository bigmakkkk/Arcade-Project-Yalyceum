import arcade
from arcade import SpriteList

from settings import SCREEN_H, SCREEN_W, TITLE
from level import load_level
from shadow import Shadow
from light import Light
from fx import Camera


class GameView(arcade.View):
    def __init__(self, level_number=1):
        super().__init__()
        self.level = load_level(level_number)
        self.key_pressed = set()

        start1 = self.level.player1
        start2 = self.level.player2

        self.player1 = Light(start1.center_x, start1.center_y)
        self.player2 = Shadow(start2.center_x, start2.center_y)

        self.players = SpriteList()
        self.players.append(self.player1)
        self.players.append(self.player2)

        self.scene = self.level.scene
        self.extra_sprites = SpriteList()
        for lst in (self.level.coin_sprites,
                    self.level.enemy_sprites,
                    self.level.door_sprites,
                    self.level.switch_p1_sprites,
                    self.level.switch_p2_sprites,
                    self.level.light_zone_sprites,
                    self.level.dark_zone_sprites):
            for s in lst:
                self.extra_sprites.append(s)

        if self.level.exit_sprite:
            self.extra_sprites.append(self.level.exit_sprite)

            self.camera = Camera(SCREEN_W, SCREEN_H)

    def on_draw(self):
        self.clear()
        self.camera.use()
        self.scene.draw()
        self.extra_sprites.draw()
        self.players.draw()


    def on_update(self, delta_time):
        self.player1.update(delta_time, self.key_pressed)
        self.player2.update(delta_time, self.key_pressed)
        self.camera.update([self.player1, self.player2],delta_time)


    def on_key_press(self, key, modifiers):
        self.key_pressed.add(key)

    def on_key_release(self, key, modifiers):
        self.key_pressed.discard(key)



class GameWindow(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_W, SCREEN_H)
        self.show_view(GameView(1))

def main():
    window = GameWindow()
    arcade.run()

if __name__ == "__main__":
    main()