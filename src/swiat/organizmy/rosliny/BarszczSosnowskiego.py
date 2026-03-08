from src.swiat.organizmy.roslina import Roslina

class BarszczSosnowskiego(Roslina):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=10)

    def akcja(self):
        sasiedzi = self._swiat.get_sasiady(self._x, self._y)

        for (nx, ny) in sasiedzi:
            if self._swiat.is_w_polu(nx, ny):
                cel = self._swiat.get_organizm(nx, ny)
                if cel and cel.czy_zwierze():
                    self._swiat.dodaj_zdarzenie(
                        f"{cel.opis()} zatruł się Barszczem Sosnowskiego! Żył: {cel.get_wiek()} lat.")
                    cel.zabij()
                    self._swiat.usun_z_planszy(cel)

    def kolizja(self, inny):
        pass

    def efekt_po_zjedzeniu(self, inny):
        inny.zabij()
        self._swiat.usun_z_planszy(inny)
        self._swiat.dodaj_zdarzenie(f"{inny.opis()} zjadł Barszcz Sosnowskiego i zginął w męczarniach. Żył: {inny.get_wiek()} lat.")

    def narysuj(self):
        return 'B'

    def get_gatunek(self):
        return "BarszczSosnowskiego"

    def zapisz_stan(self):
        return f"Barszcz {self._x} {self._y} {self._wiek}"

    def czy_zwierze(self):
        return False

    def stworz_kopie(self, x, y):
        return BarszczSosnowskiego(self._swiat, x, y)

    def get_color_hex(self):
        return "#ADFF2F"
