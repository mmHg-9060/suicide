import arcade
import ui
import constants as co
import system as sys

class BattleTestScene(arcade.View):
    def __init__(self) -> None:
        super().__init__()
        co.con_update()
        self.images = [
            ui.ImageUi("images/gui/classSelectPixel.png", co.WINDOW.width/2, co.WINDOW.height/10*7, 0.4, 0.4, 255,
                       [255, 255, 255])
        ]
        self.units = [
            sys.Unit(1, "user", )
        ]
        self.messages = [
            ui.SlowMessage("야생의 적이 튀어나왔다!", co.WINDOW.width/2, co.WINDOW.height/10*2, arcade.color.WHITE,
                           30, True, True,),
        ]
        self.buttons = [
            ui.Button( [0,0], co.WINDOW.width/10*2.6, co.WINDOW.height/10*7, co.WINDOW.width/10*2.6, co.WINDOW.height/10*6, " ", arcade.color.black, 20,
                      lambda: print("war"), False)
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

    def on_draw(self) -> None:
        self.clear()
        for message in self.messages:
            message.draw()
        for image in self.images:
            image.draw()
