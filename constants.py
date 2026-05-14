import arcade
import abc

START_WIDTH = 800
START_HEIGHT = 600
TARGET_ASPECT = START_WIDTH / START_HEIGHT

MAIN_FONT = "물마루"
WINDOW = arcade.Window(width=START_WIDTH, height=START_HEIGHT, title="Test")
WINDOW.DEBUG = True

M_SPEED = 20


def con_update():
    global WINDOW
    WINDOW = arcade.get_window()


def get_camera_viewport(window: arcade.Window) -> arcade.LBWH:
    win_w, win_h = window.width, window.height
    if win_h == 0:
        return arcade.LBWH(0, 0, START_WIDTH, START_HEIGHT)

    win_aspect = win_w / win_h
    if win_aspect > TARGET_ASPECT:
        view_h = win_h
        view_w = int(view_h * TARGET_ASPECT)
    else:
        view_w = win_w
        view_h = int(view_w / TARGET_ASPECT)

    view_x = (win_w - view_w) // 2
    view_y = (win_h - view_h) // 2
    return arcade.LBWH(view_x, view_y, view_w, view_h)


def apply_camera(camera: arcade.Camera2D, window: arcade.Window):
    camera.projection = arcade.LRBT(0, START_WIDTH, 0, START_HEIGHT)
    camera.viewport = get_camera_viewport(window)

    camera.position = (0, 0)


def clear_full_window(window: arcade.Window, color: tuple[int, int, int] | tuple[int, int, int, int]):
    window.ctx.viewport = (0, 0, window.width, window.height)
    window.ctx.scissor = None
    window.clear(color)


def screen_to_world(x: float, y: float, window: arcade.Window) -> tuple[float, float]:
    vp = get_camera_viewport(window)
    if vp.width <= 0 or vp.height <= 0:
        return x, y
    world_x = (x - vp.left) * (START_WIDTH / vp.width)
    world_y = (y - vp.bottom) * (START_HEIGHT / vp.height)
    return world_x, world_y

