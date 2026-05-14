from dataclasses import dataclass
from enum import auto

import arcade
import constants as co
import ui
import abc
import enum

def getSystemKey(self, key: int, modifiers: int) -> None:
    if key == arcade.key.F11:
        self.window.set_fullscreen(not self.window.fullscreen)
        co.con_update()
        if hasattr(self, "camera"):
            co.apply_camera(self.camera, self.window)
        if co.WINDOW.DEBUG:
            print(self.window.get_size())


@dataclass
class Stats:
    health: int
    normal_atk: int
    magic_atk: int
    normal_def: int
    magic_def: int
    speed: int
    crit: int
    mind: int
    mana: int
    ele : int #Enum을 이용해서 작성


class IOccupiable(abc.ABC) :
    @abc.abstractmethod
    def how_front (self) :
        pass
class IDoable(abc.ABC) :
    @abc.abstractmethod
    def do_operation (self, owner : "Unit", target : "IDamageable") :
        pass
    @abc.abstractmethod
    def do_input (self) :
        pass
class IAttackable(abc.ABC) :
    @abc.abstractmethod
    def attack_operation (self, do : "IAction", target : "IDamageable") :
        pass
    @abc.abstractmethod
    def attack_run (self):
        pass

class IDamageable(abc.ABC) :
    @abc.abstractmethod
    def damage_operation (self, damage : int) :
        pass
    @abc.abstractmethod
    def damage_run (self, damage : int) :
        pass

class IAction(abc.ABC) :
    @abc.abstractmethod
    def get_data (self) :
        pass
    @abc.abstractmethod
    def trigger_operation (self) :
        pass
    @abc.abstractmethod
    def trigger_run (self) :
        pass


class IDrawable(abc.ABC) :
    # 맵에서 반드시 지역 Enum으로 배치 가능 pos를 지정 후 기입할 것.
    def update_draw(self, where: str, pos: tuple[int, int], scale: tuple[int, int] = (1, 1), alpha: int = 255) -> None:
        self.where = where
        self.x = pos[0]
        self.y = pos[1]
        self.w = scale[0]
        self.h = scale[1]
        self.alpha = alpha
        self.sprite = ui.ImageUi(self.where, self.x, self.y, self.w, self.h, self.alpha)

    def draw(self) -> None:
        ui.ImageUi.draw(self.sprite)
class Unit(abc.ABC):
    def __init__(self, id: int, name: str, stats: Stats):
        self.stats = stats
        self.id = id
        self.name = name



class UnitSize(enum.Enum):
    SMALL_S = (0.75, 0.75)
    NORMAL_S = (1, 1)
    BIG_S = (1.5, 1.5)
class Elemental(enum.Enum):
    #불/물/풀/물리/마법/어둠/정신/바람/흙/종교/독
    FIRE = auto()
    WATER = auto()
    GRASS = auto()
    NORMAL = auto()
    MAGIC = auto()
    MIND = auto()
    WIND = auto()
    DARK = auto()
    EARTH = auto()
    POISON = auto()
    FAITH = auto()
class Formation(enum.Enum):
    STAY = auto()
    MY_TURN = auto()
    DEAD = auto()
    NOT_MY_TURN = auto()