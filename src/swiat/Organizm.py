from abc import ABC, abstractmethod

class Organizm(ABC):
    def __init__(self, swiat, x, y, sila, inicjatywa):
        self._swiat = swiat
        self._x = x
        self._y = y
        self._stary_x = x
        self._stary_y = y
        self._sila = sila
        self._inicjatywa = inicjatywa
        self._wiek = 0
        self._zywy = True

    @abstractmethod
    def akcja(self):
        pass

    @abstractmethod
    def kolizja(self, inny):
        pass

    def efekt_po_zjedzeniu(self, inny):
        pass

    @abstractmethod
    def narysuj(self) -> str:
        pass

    @abstractmethod
    def get_gatunek(self) -> str:
        pass

    @abstractmethod
    def zapisz_stan(self) -> str:
        pass

    @abstractmethod
    def czy_zwierze(self) -> bool:
        pass

    @abstractmethod
    def stworz_kopie(self, x, y):
        pass

    def get_x(self):
        return self._x

    def get_y(self):
        return self._y

    def get_poprzedni_x(self):
        return self._stary_x

    def get_poprzedni_y(self):
        return self._stary_y

    def get_sila(self):
        return self._sila

    def get_inicjatywa(self):
        return self._inicjatywa

    def czy_zywy(self):
        return self._zywy

    def zabij(self):
        self._zywy = False

    def set_pozycja(self, new_x, new_y):
        self._stary_x = self._x
        self._stary_y = self._y
        self._x = new_x
        self._y = new_y

    def zwieksz_sile(self, value):
        self._sila += value

    def get_wiek(self):
        return self._wiek

    def zwieksz_wiek(self):
        self._wiek += 1

    def set_sila(self, s):
        self._sila = s

    def set_wiek(self, w):
        self._wiek = w

    def opis(self):
        return f"{self.get_gatunek()}(s={self._sila}, i={self._inicjatywa})"

    def usun(self):
        self._swiat.usun_z_planszy(self)
        self.zabij()

    def get_color_hex(self):
        return "#000000"
