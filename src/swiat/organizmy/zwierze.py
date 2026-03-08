import random
from src.swiat.Organizm import Organizm

class Zwierze(Organizm):
    def __init__(self, swiat, x, y, sila, inicjatywa):
        super().__init__(swiat, x, y, sila, inicjatywa)

    def akcja(self):
        neighbors = self._swiat.get_sasiady(self._x, self._y)
        if not neighbors:
            return

        new_x, new_y = random.choice(neighbors)

        if self._swiat.is_w_polu(new_x, new_y):
            cel = self._swiat.get_organizm(new_x, new_y)

        if cel is None:
            self._swiat.usun_z_planszy(self)
            self.set_pozycja(new_x, new_y)
            self._swiat.ustaw_na_planszy(new_x, new_y, self)
        else:
            self.kolizja(cel)

    def kolizja(self, inny):
        if not inny.czy_zywy():
            return

        if self.get_gatunek() == inny.get_gatunek():
            if self.get_wiek() >= 5 and inny.get_wiek() >= 5:
                sasiedzi = self._swiat.get_sasiady(self._x, self._y)
                for new_x, new_y in sasiedzi:
                    if self._swiat.is_wolne_pole(new_x, new_y):
                        dziecko = self.stworz_kopie(new_x, new_y)
                        self._swiat.dodaj_organizm(dziecko)
                        self._swiat.dodaj_zdarzenie(
                            f"{self.opis()} rozmnożył się na ({new_x}, {new_y})"
                        )
                        return
            else:
                self._swiat.dodaj_zdarzenie(
                    f"{self.opis()} i {inny.opis()} są zbyt młode, żeby się rozmnażać."
                )
                self._swiat.usun_z_planszy(self)
                self._swiat.ustaw_na_planszy(self._stary_x, self._stary_y, self)
        else:
            if self.get_sila() >= inny.get_sila():
                if inny.czy_zwierze():
                    self._swiat.dodaj_zdarzenie(
                        f"{self.opis()} zabił {inny.opis()}. Żył: {inny.get_wiek()} lat."
                    )

                inny.efekt_po_zjedzeniu(self)
                inny.zabij()
                self._swiat.usun_z_planszy(inny)
                self._swiat.usun_z_planszy(self)
                self.set_pozycja(inny.get_x(), inny.get_y())
                self._swiat.ustaw_na_planszy(self._x, self._y, self)
            else:
                self.zabij()
                self._swiat.usun_z_planszy(self)
