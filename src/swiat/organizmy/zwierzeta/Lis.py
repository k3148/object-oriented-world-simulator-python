from src.swiat.organizmy.zwierze import Zwierze
import random

class Lis(Zwierze):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=3, inicjatywa=7)

    def akcja(self):
        sasiedzi = self._swiat.get_sasiady(self._x, self._y)
        losowe_pola = random.sample(sasiedzi, len(sasiedzi))

        for _ in range(10):
            if not losowe_pola:
                break

            new_x, new_y = losowe_pola.pop()

            if not self._swiat.is_w_polu(new_x, new_y):
                continue

            cel = self._swiat.get_organizm(new_x, new_y)

            if cel is None or cel.get_sila() <= self._sila:
                self._swiat.usun_z_planszy(self)
                self._x, self._y = new_x, new_y

                if cel is None:
                    self._swiat.ustaw_na_planszy(new_x, new_y, self)
                else:
                    self.kolizja(cel)
                return
            else:
                self._swiat.dodaj_zdarzenie(f"{self.opis()} wyczuł zagrożenie {cel.opis()}")

    def narysuj(self):
        return 'L'

    def get_gatunek(self):
        return "Lis"

    def czy_zwierze(self):
        return True

    def stworz_kopie(self, x, y):
        return Lis(self._swiat, x, y)

    def zapisz_stan(self):
        return f"Lis {self._x} {self._y} {self._wiek} {self._sila}"

    def get_color_hex(self):
        return "#FFA500"
