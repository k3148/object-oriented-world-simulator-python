from src.swiat.organizmy.roslina import Roslina

class WilczeJagody(Roslina):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=99)

    def efekt_po_zjedzeniu(self, inny):
        inny.zabij()
        self._swiat.usun_z_planszy(inny)
        self._swiat.dodaj_zdarzenie(
            f"{inny.opis()} zjadł Wilcze Jagody i zginął! Żył: {inny.get_wiek()} lat."
        )

    def narysuj(self):
        return 'J'

    def get_gatunek(self):
        return "WilczeJagody"

    def czy_zwierze(self):
        return False

    def stworz_kopie(self, x, y):
        return WilczeJagody(self._swiat, x, y)

    def zapisz_stan(self):
        return f"WilczeJagody {self._x} {self._y} {self._wiek}"

    def get_color_hex(self):
        return "#4B0082"
