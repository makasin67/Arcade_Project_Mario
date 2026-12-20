import arcade
from code.config import *

class Platformer(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, TITLE)

        self.player = None
        self.players = arcade.SpriteList()
        self.platforms = arcade.SpriteList()
        self.physics = None

        self.left_pressed = False
        self.right_pressed = False

        arcade.set_background_color(arcade.color.SKY_BLUE)

    def setup(self):
        grass_path = "images/ground_texture.png"

        # Травяная дорога по всей ширине окна
        for y in range(0, HEIGHT // 4, TILE_SIZE):
            for x in range(0, WIDTH + TILE_SIZE, TILE_SIZE):
                tile = arcade.Sprite(grass_path)
                tile.center_x = x
                tile.center_y = y
                self.platforms.append(tile)


        # Временный герой
        self.player = arcade.SpriteSolidColor(
            32,
            44,
            color=arcade.color.RED,
        )
        self.player.center_x = 100
        self.player.center_y = 100
        self.players.append(self.player)

        self.physics = arcade.PhysicsEnginePlatformer(
            self.player,
            self.platforms,
            gravity_constant=GRAVITY,
        )

    def on_draw(self):
        self.clear()
        self.platforms.draw()
        self.players.draw()

    def on_update(self, delta_time):
        self.player.change_x = 0

        if self.left_pressed:
            self.player.change_x = -PLAYER_SPEED
        if self.right_pressed:
            self.player.change_x = PLAYER_SPEED

        self.physics.update()

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = True
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = True
        elif key in (arcade.key.SPACE, arcade.key.UP, arcade.key.W):
            if self.physics.can_jump():
                self.player.change_y = JUMP_SPEED

    def on_key_release(self, key, modifiers):
        if key in (arcade.key.LEFT, arcade.key.A):
            self.left_pressed = False
        elif key in (arcade.key.RIGHT, arcade.key.D):
            self.right_pressed = False