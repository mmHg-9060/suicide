import arcade


#상수 불러오기
import constants as co



def drawHideText(text: str, x: float, y: float, color: tuple[int, int, int], fontS: int, hideColor: tuple[int, int, int], hideS: int=10, center: bool=False):
    if center:
        text_obj = arcade.Text(text, x, y, color, fontS, anchor_x="center", anchor_y="center")

        recX = text_obj.content_width + hideS
        recY = text_obj.content_height + (hideS/2)

        arcade.draw_lbwh_rectangle_filled(x-(recX/2), y-(recY/2), recX, recY, hideColor,)
        arcade.draw_text(text, x, y, color, fontS,
                         anchor_x="center", anchor_y="center", font_name=co.MAIN_FONT
                         )
    else:
        text_obj = arcade.Text(
            text,
            x,
            y,
            color,
            fontS,
            anchor_x="left",
            anchor_y="bottom",
            font_name=co.MAIN_FONT
        )

        padding = hideS / 2

        recX = text_obj.content_width + padding * 2
        recY = text_obj.content_height + padding * 2

        arcade.draw_lbwh_rectangle_filled(
            x - padding,
            y - padding,
            recX,
            recY,
            hideColor
        )

        text_obj.draw()
class Button():
    def __init__(self, map_pos: [int, int], x: float, y: float, w: float, h: float, text: str, color: tuple[int, int, int], font_size: int, func: callable, fill: bool, cen: bool = False) -> None:
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.text = text
        self.color = color
        self.font_size = font_size
        self.func = func
        self.map_pos = map_pos
        self.fill = fill
        self.center = cen
        if self.center:
            self.x -= self.w/2
            self.y -= self.h/2

    def draw(self):
        if self.fill == False:
            arcade.draw_lbwh_rectangle_outline(self.x, self.y, self.w, self.h, self.color, border_width=2)
        else:
            arcade.draw_lbwh_rectangle_filled(self.x, self.y, self.w, self.h, self.color)

        if self.center == False:
            arcade.draw_text(self.text, self.x+self.w/2, self.y+self.h/2, self.color, self.font_size, anchor_x="center", anchor_y="center", font_name=co.MAIN_FONT)
        else:
            arcade.draw_text(self.text, self.x, self.y, self.color, self.font_size, anchor_x="center", anchor_y="center", font_name=co.MAIN_FONT)

    def press(self, x: int, y: int, button: int, modifiers: int):
        if self.x <= x <= self.x+self.w and self.y <= y <= self.y+self.h:
            self.func()

class SlowMessage():
    def __init__(self, text: str, x: float, y: float, color: tuple[int, int, int], font_size: int,  fill: bool, center:bool = False,
                 fi: bool = False,hide: tuple[int,int,int] = [0,0,0], speed: float = co.M_SPEED) -> None:
        self.message = ""
        self.text = text
        self.x = x
        self.y = y
        self.color = color
        self.font_size = font_size
        self.index = 0
        self.time = 0
        self.speed = speed
        self.fill = fill
        self.hide = hide
        self.center = center
        self.fi = fi
        if center:
            text_obj = arcade.Text(
                self.text,
                self.x,
                self.y,
                self.color,
                self.font_size,
                anchor_x="center",
                anchor_y="center",
                font_name=co.MAIN_FONT
            )
            self.x -= text_obj.content_width/2


    def timer(self, delta_time: float):

        self.time += self.speed*delta_time

        if self.time >= 1:

            self.time = 0

            if self.index < len(self.text):
                self.message += self.text[self.index]
                self.index += 1

    def draw(self):
        if self.fi:
            return
        if self.fill:
            drawHideText(self.message, self.x, self.y, self.color, self.font_size, self.hide, 10, False)
        else:
            arcade.draw_text(self.message, self.x, self.y, self.color, self.font_size, anchor_x="left", anchor_y="top", font_name=co.MAIN_FONT)

    def getTalkKey(self, key: int, modifiers: int) -> None:
        if (key == arcade.key.SPACE or key == arcade.key.ENTER) and self.index == len(self.text):
            self.fi = True
        if key == arcade.key.X:
            self.index = len(self.text)
            self.message = self.text

class TextUi():
    def __init__(self, text: str, x: float, y: float, color: tuple[int, int, int], font_size: int,  fill: bool, hide: tuple[int,int,int] = [0,0,0]) -> None:
        self.text = text
        self.x = x
        self.y = y
        self.color = color
        self.font_size = font_size
        self.fill = fill
        self.hide = hide



    def draw(self):
        if self.fill:
            drawHideText(self.text, self.x, self.y, self.color, self.font_size, self.hide, 10, True)
        else:
            arcade.draw_text(self.text, self.x, self.y, self.color, self.font_size, anchor_x="center", anchor_y="center", font_name=co.MAIN_FONT)

class ImageUi():
    def __init__(self, where: str, x: float, y: float, w: float, h:float, alpha: int,
                  color: tuple[int,int,int] = [255,255,255]) -> None:
        self.where = arcade.load_texture(where)
        self.x = x
        self.y = y
        self.w = w * self.where.width
        self.h = h * self.where.height
        self.alpha = alpha
        self.color = color
        self.rect = arcade.LBWH(self.x-(self.w/2), self.y-(self.h/2), self.w, self.h)


    def draw(self):

        arcade.draw_texture_rect(self.where, self.rect, alpha= self.alpha)
