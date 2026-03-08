from src.swiat.organizmy.roslina import Roslina

class Mlecz(Roslina):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=0)

    def akcja(self):
        for i in range(3):
            super().akcja()

    def efekt_po_zjedzeniu(self, inny):
        self._swiat.dodaj_zdarzenie(
            f"{inny.opis()} pozbył się {self.opis()} ostatniego w tym sezonie. "
            f"Mlecz rósł przez: {self._wiek} lat."
        )

    def narysuj(self):
        return 'M'

    def get_gatunek(self):
        return "Mlecz"

    def czy_zwierze(self):
        return False

    def stworz_kopie(self, x, y):
        return Mlecz(self._swiat, x, y)

    def zapisz_stan(self):
        return f"Mlecz {self._x} {self._y} {self._wiek}"

    def get_color_hex(self):
        return "#FFFF00"
