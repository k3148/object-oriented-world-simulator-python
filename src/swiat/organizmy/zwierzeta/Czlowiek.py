from src.swiat.organizmy.zwierze import Zwierze

class Czlowiek(Zwierze):
    def __init__(self, swiat, x, y):
        super().__init__(swiat, x, y, sila=5, inicjatywa=4)
        self._cooldown = 0
        self._aktywne_tury = 0
        self._kierunek_x = 0
        self._kierunek_y = 0
        self._sila_przed_eliksirem = 5

    def akcja(self):
        if not self.czy_zywy():
            return
        if self._kierunek_x == 0 and self._kierunek_y == 0:
            return

        if self._aktywne_tury > 0:
            self._aktywne_tury -= 1
            if self._sila > self._sila_przed_eliksirem:
                self._sila -= 1
            if self._aktywne_tury == 0:
                self._sila = self._sila_przed_eliksirem
                self._cooldown = 5
        elif self._cooldown > 0:
            self._cooldown -= 1

        new_x = self._x + self._kierunek_x
        new_y = self._y + self._kierunek_y

        if self._swiat.is_w_polu(new_x, new_y):
            cel = self._swiat.get_organizm(new_x, new_y)
            if cel is None:
                self._swiat.usun_z_planszy(self)
                self._x, self._y = new_x, new_y
                self._swiat.ustaw_na_planszy(new_x, new_y, self)
            else:
                self.kolizja(cel)

        self._kierunek_x = 0
        self._kierunek_y = 0

    def kolizja(self, inny):
        if self._sila >= inny.get_sila():
            if inny.czy_zwierze():
                self._swiat.dodaj_zdarzenie(f"{self.opis()} pokonał {inny.opis()}. Żył: {inny.get_wiek()} lat.")
            else:
                inny.efekt_po_zjedzeniu(self)
            inny.zabij()
            self._swiat.usun_z_planszy(inny)

            self._swiat.usun_z_planszy(self)
            self._x, self._y = inny.get_x(), inny.get_y()
            self._swiat.ustaw_na_planszy(self._x, self._y, self)
        else:
            if inny.czy_zwierze():
                self._swiat.dodaj_zdarzenie(f"{self.opis()} został zabity przez {inny.opis()}. Żył: {self._wiek} lat.")
            else:
                self._swiat.dodaj_zdarzenie(f"{self.opis()} zatruł się {inny.opis()}. Żył: {self._wiek} lat.")
            self.zabij()
            self._swiat.usun_z_planszy(self)

    def aktywuj_eliksir(self):
        if not self.czy_zywy():
            return

        if self._cooldown == 0 and self._aktywne_tury == 0:
            self._sila_przed_eliksirem = self._sila
            self._sila = 10
            self._aktywne_tury = 5
            self._swiat.dodaj_zdarzenie("Człowiek wypił Eliksir! Siła: 10")
        else:
            self._swiat.dodaj_zdarzenie("Człowiek nie może jeszcze użyć eliksiru.")

    def ustaw_kierunek(self, dx, dy):
        self._kierunek_x = dx
        self._kierunek_y = dy

    def wczytaj_eliksir(self, aktywne, cd):
        self._aktywne_tury = aktywne
        self._cooldown = cd

    def narysuj(self):
        return 'C'

    def get_gatunek(self):
        return "Czlowiek"

    def zapisz_stan(self):
        return f"Czlowiek {self._x} {self._y} {self._wiek} {self._sila} {self._aktywne_tury} {self._cooldown}"

    def czy_zwierze(self):
        return True

    def stworz_kopie(self, x, y):
        return Czlowiek(self._swiat, x, y)

    def get_color_hex(self):
        return "#F0DCAD"
