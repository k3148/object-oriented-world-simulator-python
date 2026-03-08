from src.swiat.organizmy.zwierze import Zwierze

class Wilk(Zwierze):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=9, inicjatywa=5)

    def narysuj(self):
        return 'W'

    def get_gatunek(self):
        return "Wilk"

    def czy_zwierze(self):
        return True

    def stworz_kopie(self, x, y):
        return Wilk(self._swiat, x, y)

    def zapisz_stan(self):
        return f"Wilk {self._x} {self._y} {self._wiek} {self._sila}"

    def get_color_hex(self):
        return "#808080"
