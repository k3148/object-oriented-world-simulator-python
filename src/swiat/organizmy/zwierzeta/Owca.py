from src.swiat.organizmy.zwierze import Zwierze

class Owca(Zwierze):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=4, inicjatywa=4)

    def narysuj(self):
        return 'O'

    def get_gatunek(self):
        return "Owca"

    def czy_zwierze(self):
        return True

    def stworz_kopie(self, x, y):
        return Owca(self._swiat, x, y)

    def zapisz_stan(self):
        return f"Owca {self._x} {self._y} {self._wiek} {self._sila}"

    def get_color_hex(self):
        return "#FFFFFF"
