import random
from src.swiat.organizmy.zwierze import Zwierze

class Zolw(Zwierze):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=2, inicjatywa=1)

    def akcja(self):
        if random.randint(0, 3) == 0:
            super().akcja()

    def kolizja(self, inny):
        if inny.get_sila() < 5 and inny.czy_zwierze():
            self._swiat.dodaj_zdarzenie(f"{self.opis()} odparł atak {inny.opis()}")
            self._swiat.ustaw_na_planszy(inny.get_poprzedni_x(), inny.get_poprzedni_y(), inny)
        else:
            super().kolizja(inny)

    def narysuj(self):
        return 'Z'

    def get_gatunek(self):
        return "Zolw"

    def czy_zwierze(self):
        return True

    def stworz_kopie(self, x, y):
        return Zolw(self._swiat, x, y)

    def zapisz_stan(self):
        return f"Zolw {self._x} {self._y} {self._wiek} {self._sila}"

    def get_color_hex(self):
        return "#228B22"
