from src.swiat.organizmy.roslina import Roslina

class Trawa(Roslina):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=0)

    def efekt_po_zjedzeniu(self, inny):
        self._swiat.dodaj_zdarzenie(
            f"{inny.opis()} zjadł trawę {self.opis()}. Trawa rosła przez: {self._wiek} lat."
        )

    def narysuj(self):
        return 'T'

    def get_gatunek(self):
        return "Trawa"

    def czy_zwierze(self):
        return False

    def stworz_kopie(self, x, y):
        return Trawa(self._swiat, x, y)

    def zapisz_stan(self):
        return f"Trawa {self._x} {self._y} {self._wiek}"

    def get_color_hex(self):
        return "#7CFC00"
