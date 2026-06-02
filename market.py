import arcade
import ui
import constants as co
import system as sys
import random

inventory = {
    
}

class ShopItem:
    def __init__(self, name: str, price: int, stock: int):
        self.name = name
        self.price = price
        self.stock = stock

class MarketView(arcade.View):
    def __init__(self, floor: int) -> None:
        super().__init__()
        self.camera = arcade.Camera2D()
        co.con_update()
        co.apply_camera(self.camera, self.window)
        self.floor = floor
        self.user_money = 3000 + (floor * 500)
        self.items = [
            ShopItem("회복 포션", 500, 3)
        ]
        self.button = []
        self.texts = []
        self.messages = []
        self.refresh_ui()
        self.window.background_color = arcade.color.BLACK
    
    def refresh_ui(self):
        self.button.clear()
        self.texts.clear()
        
        self.texts.append(
            ui.TextUi(f"{self.floor}층 상점", co.START_WIDTH/2, co.START_HEIGHT/10*8.5, arcade.color.WHITE, 40, False)
        )
        self.texts.append(
            ui.TextUi(f"골드: {self.user_money}G", co.START_WIDTH/2, co.START_HEIGHT/10*7.5, arcade.color.WHITE, 20, False)
        )
        start_y = co.START_HEIGHT / 10 * 5.5
        gap_y = 80

        for i, item in enumerate(self.items):
            current_y = start_y - (i * gap_y)
            info_text = f"{item.name} - {item.price}G (재고: {item.stock}개)"
            self.texts.append(
                ui.TextUi(info_text, co.START_WIDTH/2 - 80, current_y, arcade.color.WHITE, 16, False)
            )

            self.button.append(
                ui.Button(
                    [0, i],
                    co.START_WIDTH/2 + 200, current_y,
                    80, 40,
                    "구매", arcade.color.APPLE_GREEN, 16,
                    lambda target=item: self.buy_item(target),
                    False, True
                )
            )
        self.button.append(
            ui.Button(
                [0, len(self.items)],
                co.START_WIDTH/2, co.START_HEIGHT/10 * 1.5,
                240, 50,
                "내려가기", arcade.color.WHITE, 20,
                self.go_next_floor,
                False, True
            )
        )

    def buy_item(self, item: ShopItem):
        if item.stock <= 0:
            self.show_message(f"{item.name}은/는 매진되었습니다!", arcade.color.RED)
            return
        if self.user_money < item.price:
            self.show_message(f"골드가 부족합니다!", arcade.color.RED)
            return
        
        self.user_money -= item.price
        item.stock -= 1
        self.show_message(f"{item.name}을 구매했습니다. 현재 보유금 {self.user_money}입니다.", arcade.color.BLUE)
        self.refresh_ui()
    
    def go_next_floor(self):
        import main
        next_loading_view = main.StartView(next_floor=self.floor+1)
        self.window.show_view(next_loading_view)

    def show_message(self, text: str, color: tuple):
        self.messages.clear()
        self.messages.append(
            ui.SlowMessage(text, co.START_WIDTH/2, co.START_HEIGHT/10*3, color, 18, True, arcade.color.BLACK)
        )
    
    def on_update(self, delta_time: float):
        for message in self.messages:
            message.timer(delta_time)
    
    def on_key_press(self, key: int, modifiers: int) -> None:
        sys.getSystemKey(self, key, modifiers)
        for message in self.messages:
            message.getTalkKey(key, modifiers)

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> None:
        x, y = co.screen_to_world(x, y, self.window)
        for btn in self.button:
            btn.press(x, y, button, modifiers)
    
    def on_draw(self) -> None:
        co.clear_full_window(self.window, arcade.color.BLACK)
        co.apply_camera(self.camera, self.window)
        self.camera.use()
        arcade.draw_lbwh_rectangle_outline(30, 30, co.START_WIDTH-60, co.START_HEIGHT-60, arcade.color.WHITE, border_width=7)
        for textUi in self.texts:
            textUi.draw()
        for button in self.button:
            button.draw()
        for message in self.messages:
            message.draw()
    
    def on_resize(self, width: int, height: int):
        super().on_resize(width, height)
        co.apply_camera(self.camera, self.window)

