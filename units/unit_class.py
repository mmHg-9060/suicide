import arcade
import constants as co
import system as sys
import ui
import abc

class UnitClass(sys.Unit, sys.IOccupiable, sys.IDrawable, sys.IDamageable, sys.IDoable):
        def __init__(self, id: int, name: str, stats: sys.Stats, user_con: bool = False):
                super().__init__(id, name, stats)
                self.stats = stats
                self.stats_eff = None
                self.id = id
                self.name = name
                self.formation = None
                self.is_user_con = user_con
        def how_front(self):
                front_value = self.stats.speed + self.stats_eff.speed
                return front_value
        def do_operation(self, owner: "Unit", target: "IDamageable"):

        def do_input(self):
                if self.formation != sys.Formation.MY_TURN:
                        return
                if self.is_user_con:

                return




