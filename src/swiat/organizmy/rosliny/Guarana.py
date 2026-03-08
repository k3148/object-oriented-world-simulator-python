from src.swiat.organizmy.roslina import Roslina

class Guarana(Roslina):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=0)

    def efekt_po_zjedzeniu(self, inny):
        inny.zwieksz_sile(3)
        self._swiat.dodaj_zdarzenie(
            f"{inny.opis()} zjadł Guaranę i zyskał +3 siły. Guarana rosła przez: {self._wiek} lat."
        )

    def narysuj(self):
        return 'G'

    def get_gatunek(self):
        return "Guarana"

    def czy_zwierze(self):
        return False

    def zapisz_stan(self):
        return f"Guarana {self._x} {self._y} {self._wiek}"

    def stworz_kopie(self, x, y):
        return Guarana(self._swiat, x, y)

    def get_color_hex(self):
        return "#FF0000"
