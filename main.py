import arcade
import random
import ui

import scenes.select_char

import constants as co
import system as sys

import market as mk

arcade.load_font("fonts/Mulmaru/Mulmaru.ttf")

window = co.WINDOW
window.center_window()



class StartView(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        self.camera = arcade.Camera2D()
        co.con_update()
        co.apply_camera(self.camera, self.window)
        self.whatText = "Unknown Floor"
        self.textSizeOn = True
        self.textSize = 140
        self.textLen = self.textSize*len(self.whatText)
        self.textX = -self.textLen/2
        self.r, self.g, self.b = 255, 255, 255

    def on_update(self, delta_time: float):
        self.textX += 6;
        self.r = (self.r+random.randint(0, 25))%255
        self.g = (self.g+random.randint(0, 25))%255
        self.b = (self.b + random.randint(0, 25)) % 255
        self.textX = -self.textLen/2 if self.textX > co.START_WIDTH + self.textLen else self.textX
        self.textColor = (
            self.r,
            self.g,
            self.b,
        )
        # self.textSize += 1 if self.textSizeOn else -1
        # if self.textSize < 50 or self.textSize > 200:
        #     self.textSizeOn = not self.textSizeOn

    def on_key_press(self, key: int, modifiers: int) -> None:
        if key == arcade.key.SPACE:
            co.WINDOW.show_view(MainMenuView())
        sys.getSystemKey(self, key, modifiers)
    def on_draw(self) -> None:
        co.clear_full_window(self.window, arcade.color.BLACK)
        co.apply_camera(self.camera, self.window)
        self.camera.use()
        arcade.draw_text(
            self.whatText,
            self.textX,
            300,
            self.textColor,
            font_size=self.textSize,
            anchor_x="center",
            anchor_y="center",
            font_name = co.MAIN_FONT
        )

    def on_resize(self, width: int, height: int):
        super().on_resize(width, height)
        co.apply_camera(self.camera, self.window)


class MainMenuView(arcade.View):

    def __init__(self) -> None:
        super().__init__()
        co.con_update()
        self.camera = arcade.Camera2D()
        co.apply_camera(self.camera, self.window)
        self.buttons = [
            ui.Button([0, 0], co.START_WIDTH/10*7, (co.START_HEIGHT/6*4)/5*5, 200, 50, "START", arcade.color.WHITE, 20,
                      lambda: co.WINDOW.show_view(scenes.select_char.SelectCharScene()), False),
            ui.Button([0, 1], co.START_WIDTH/10*7, (co.START_HEIGHT/6*4) / 5 * 4, 200, 50, "CREDIT", arcade.color.WHITE, 20,
                   lambda: co.WINDOW.show_view(mk.MarketView(1)), False),
            ui.Button([0, 2], co.START_WIDTH/10*7, (co.START_HEIGHT/6*4) / 5 * 3, 200, 50, "SETTING", arcade.color.WHITE, 20,
                   lambda: print("Start"), False),
            ui.Button([0, 2], co.START_WIDTH / 10 * 7, (co.START_HEIGHT /6*4) / 5 * 2, 200, 50, "EXIT", arcade.color.WHITE,
                   20,
                   lambda: print("Start"), False),
        ]
        self.messages = [
            ui.SlowMessage("hello world", 100, 100, [255, 255, 255], 20, True, False,)
        ]
        self.texts = [
            ui.TextUi("MAIN MENU", co.START_WIDTH/2, co.START_HEIGHT/10*9.5, arcade.color.WHITE, 50 ,True, arcade.color.BLACK,)
        ]
        window.background_color = arcade.color.BLACK

    def on_update(self, delta_time):
        for message in self.messages:
            message.timer(delta_time)
        pass

    def on_key_press(self, key: int, modifiers: int) -> None:
        sys.getSystemKey(self, key, modifiers)

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> None:
        x, y = co.screen_to_world(x, y, self.window)
        for btn in self.buttons:
            btn.press(x, y, button, modifiers)

    def on_draw(self) -> None:
        co.clear_full_window(self.window, arcade.color.BLACK)
        co.apply_camera(self.camera, self.window)
        self.camera.use()
        arcade.draw_lbwh_rectangle_outline(30, 30, co.START_WIDTH-60, co.START_HEIGHT-60, arcade.color.WHITE
                                          , border_width=7)
        ui.drawHideText("v.Alpha 1.0", 50, 10, arcade.color.GRAY, 10, arcade.color.BLACK, 0, True)
        for button in self.buttons:
            button.draw()

        for message in self.messages:
            message.draw()
        for textUi in self.texts:
            textUi.draw()

    def on_resize(self, width: int, height: int):
        super().on_resize(width, height)
        co.apply_camera(self.camera, self.window)

def main() -> None:
    game = StartView()
    window.show_view(game)
    arcade.run()


if __name__ == "__main__":
    main()
