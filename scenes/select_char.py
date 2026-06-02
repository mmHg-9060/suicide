import arcade

import ui
import constants as co
import system as sys



class SelectCharScene(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        co.con_update()
        self.camera = arcade.Camera2D()
        co.apply_camera(self.camera, self.window)
        self.images = [
            ui.ImageUi("images/gui/class_sel_war.png", co.START_WIDTH/10*1, co.START_HEIGHT/10*7, 0.38, 0.38, 255,
                       [255, 255, 255]),
            ui.ImageUi("images/gui/class_sel_ass.png", co.START_WIDTH / 10 * 3, co.START_HEIGHT / 10 * 7, 0.38, 0.38,
                       255,
                       [255, 255, 255]),
            ui.ImageUi("images/gui/class_sel_mag.png", co.START_WIDTH / 10 * 5, co.START_HEIGHT / 10 * 7, 0.38, 0.38,
                       255,
                       [255, 255, 255]),
            ui.ImageUi("images/gui/class_sel_arc.png", co.START_WIDTH / 10 * 7, co.START_HEIGHT / 10 * 7, 0.38, 0.38,
                       255,
                       [255, 255, 255]),
            ui.ImageUi("images/gui/class_sel_kni.png", co.START_WIDTH / 10 * 9, co.START_HEIGHT / 10 * 7, 0.38, 0.38,
                       255,
                       [255, 255, 255])
        ]
        self.messages = [
            ui.SlowMessage("안녕하세요", co.START_WIDTH/2, co.START_HEIGHT/10*2, arcade.color.WHITE,
                           30, True, True,),
            ui.SlowMessage("당신은 무엇입니까?", co.START_WIDTH / 2, co.START_HEIGHT / 10 * 2, arcade.color.WHITE,
                           30, True, True, )
        ]
        self.buttons = [
            ui.Button( [0,0], co.START_WIDTH/10*1, co.START_HEIGHT/10*7, co.START_WIDTH/10*2,
                       co.START_HEIGHT/10*4.8, "war", arcade.color.GRAY, 20,
                      lambda: print("war"), False, True),
            ui.Button([0, 1], co.START_WIDTH / 10 *3 , co.START_HEIGHT / 10 * 7, co.START_WIDTH / 10 * 2,
                      co.START_HEIGHT / 10 * 4.8, " ", arcade.color.GRAY, 20,
                      lambda: print("ass"), False, True),
            ui.Button([0, 2], co.START_WIDTH / 10 * 5, co.START_HEIGHT / 10 * 7, co.START_WIDTH / 10 * 2,
                      co.START_HEIGHT / 10 * 4.8, " ", arcade.color.GRAY, 20,
                      lambda: print("mag"), False, True),
            ui.Button([0, 3], co.START_WIDTH / 10 * 7, co.START_HEIGHT / 10 * 7, co.START_WIDTH / 10 * 2,
                      co.START_HEIGHT / 10 * 4.8, " ", arcade.color.GRAY, 20,
                      lambda: print("arc"), False, True),
            ui.Button([0, 4], co.START_WIDTH / 10 * 9, co.START_HEIGHT / 10 * 7, co.START_WIDTH / 10 * 2,
                      co.START_HEIGHT / 10 * 4.8, " ", arcade.color.GRAY, 20,
                      lambda: print("kni"), False, True),
        ]
    def on_key_press(self, key, modifiers):
        sys.getSystemKey(self, key, modifiers)
        for message in self.messages:
            if len(message.text) != len(message.message) or message.fi == False:
                message.getTalkKey(key, modifiers)
                break
        pass

    def on_update(self, delta_time):
        for message in self.messages:
            message.timer(delta_time)
            if len(message.text) != len(message.message) or message.fi == False:
                break
        pass

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> None:
        x, y = co.screen_to_world(x, y, self.window)
        for btn in self.buttons:
            btn.press(x, y, button, modifiers)

    def on_draw(self) -> None:
        co.clear_full_window(self.window, arcade.color.BLACK)
        co.apply_camera(self.camera, self.window)
        self.camera.use()
        for message in self.messages:
            message.draw()
        for image in self.images:
            image.draw()
        for btn in self.buttons:
            btn.draw()

    def on_resize(self, width: int, height: int):
        super().on_resize(width, height)
        co.apply_camera(self.camera, self.window)
