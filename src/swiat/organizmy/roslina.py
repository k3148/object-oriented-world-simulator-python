import random
from src.swiat.Organizm import Organizm

class Roslina(Organizm):
    def __init__(self, swiat, x, y, sila):
        super().__init__(swiat, x, y, sila, 0)

    def akcja(self):
        if random.randint(0, 99) >= 5:
            return

        sasiedzi = self._swiat.get_sasiady(self._x, self._y)
        random.shuffle(sasiedzi)

        for new_x, new_y in sasiedzi:
            if self._swiat.is_wolne_pole(new_x, new_y):
                nowa_roslina = self.stworz_kopie(new_x, new_y)
                self._swiat.dodaj_organizm(nowa_roslina)
                self._swiat.dodaj_zdarzenie(
                    f"{self.opis()} rozrosła się na ({new_x}, {new_y})"
                )
                break

    def kolizja(self, inny):
        pass

    def efekt_po_zjedzeniu(self, inny):
        pass
