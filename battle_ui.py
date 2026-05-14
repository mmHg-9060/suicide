import arcade
import ui
import constants as co
import system as sys
import abc
import enum

class BattleUiType(enum.Enum):
    MENU = [
        ui.Button([0, 0], co.WINDOW.width/4, co.WINDOW.height/10*3,
                  co.WINDOW.width/10*4, co.WINDOW.height/10*1.5, "공격", arcade.color.WHITE, 30,
                  lambda: print("kni"), False, True),
        ui.Button([1, 0], co.WINDOW.width / 4*3, co.WINDOW.height / 10 * 3,
                  co.WINDOW.width / 10 * 4, co.WINDOW.height / 10 * 1.5, "행동", arcade.color.WHITE, 30,
                  lambda: print("kni"), False, True),
        ui.Button([0, 1], co.WINDOW.width / 4, co.WINDOW.height / 10,
                  co.WINDOW.width / 10 * 4, co.WINDOW.height / 10 * 1.5, "장비", arcade.color.WHITE, 30,
                  lambda: print("kni"), False, True),
        ui.Button([1, 1], co.WINDOW.width / 4*3, co.WINDOW.height / 10,
                  co.WINDOW.width / 10 * 4, co.WINDOW.height / 10 * 1.5, "휴식", arcade.color.WHITE, 30,
                  lambda: print("kni"), False, True),

    ]

class BattleMenu :
    def __init__(self) -> None:
        self.x = co.WINDOW.width/2
        self.y = co.WINDOW.height/10*2
        self.w = co.START_WIDTH
        self.h = co.START_HEIGHT/10*4
        self.btn_list = BattleUiType.MENU

    def draw(self) -> None:
        arcade.draw_lbwh_rectangle_outline(self.x-(self.w/2), self.y-(self.h/2), self.w, self.h, arcade.color.WHITE, border_width=7)
