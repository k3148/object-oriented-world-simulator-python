from src.swiat.organizmy.zwierze import Zwierze
import random

class Antylopa(Zwierze):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=4, inicjatywa=4)

    def akcja(self):
        sasiedzi = self._swiat.get_sasiady(self._x, self._y)
        skoki = [(2 * (nx - self._x) + self._x, 2 * (ny - self._y) + self._y) for nx, ny in sasiedzi]
        skoki = [pos for pos in skoki if self._swiat.is_w_polu(*pos)]

        if not skoki:
            return

        new_x, new_y = random.choice(skoki)
        cel = self._swiat.get_organizm(new_x, new_y)

        if cel is None:
            self._swiat.usun_z_planszy(self)
            self._x, self._y = new_x, new_y
            self._swiat.ustaw_na_planszy(new_x, new_y, self)
        else:
            self.kolizja(cel)

    def kolizja(self, inny):
        if inny.czy_zwierze():
            if random.choice([True, False]):
                sasiedzi = self._swiat.get_sasiady(self.x, self.y)
                wolne = [pos for pos in sasiedzi if self._swiat.is_wolne_pole(*pos)]
                if wolne:
                    new_x, new_y = random.choice(wolne)
                    self._swiat.usun_z_planszy(self)
                    self.set_pozycja(new_x, new_y)
                    self._swiat.ustaw_na_planszy(new_x, new_y, self)
                    self._swiat.dodaj_zdarzenie(f"{self.opis()} uciekła z walki na ({new_x}, {new_y})")
                    return
        super().kolizja(inny)

    def narysuj(self):
        return 'A'

    def get_gatunek(self):
        return "Antylopa"

    def zapisz_stan(self):
        return f"Antylopa {self._x} {self._y} {self._wiek} {self._sila}"

    def czy_zwierze(self):
        return True

    def stworz_kopie(self, x, y):
        return Antylopa(self._swiat, x, y)

    def get_color_hex(self):
        return "#D2691E"
