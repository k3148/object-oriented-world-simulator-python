from abc import ABC, abstractmethod

class Swiat(ABC):
    MAKS_LOGOW = 100

    def __init__(self, N: int, M: int):
        self._N = N
        self._M = M
        self._plansza = [[None for _ in range(N)] for _ in range(M)]
        self._organizmy = []
        self._log_zdarzen = []

    def get_szerokosc(self):
        return self._N

    def get_wysokosc(self):
        return self._M

    def dodaj_organizm(self, organizm):
        self._organizmy.append(organizm)
        self.ustaw_na_planszy(organizm.get_x(), organizm.get_y(), organizm)

    def ustaw_na_planszy(self, x, y, organizm):
        if self.is_w_polu(x, y):
            self._plansza[y][x] = organizm

    def get_organizm(self, x, y):
        if self.is_w_polu(x, y):
            return self._plansza[y][x]
        return None

    def usun_z_planszy(self, organizm):
        x, y = organizm.get_x(), organizm.get_y()
        if self.is_w_polu(x, y):
            self._plansza[y][x] = None

    def is_w_polu(self, x, y):
        return 0 <= x < self._N and 0 <= y < self._M

    def is_wolne_pole(self, x, y):
        return self.is_w_polu(x, y) and self.get_organizm(x, y) is None

    def wykonaj_ture(self):
        for org in self._organizmy:
            if org.czy_zywy():
                org.zwieksz_wiek()

        self._organizmy.sort(key=lambda org: (-org.get_inicjatywa(), -org.get_wiek()))

        for org in self._organizmy:
            if org.czy_zywy():
                org.akcja()

    def dodaj_zdarzenie(self, tekst):
        if len(self._log_zdarzen) < self.MAKS_LOGOW:
            self._log_zdarzen.append(tekst)

    def wyczysc_log_zdarzen(self):
        self._log_zdarzen.clear()

    def wypisz_log_zdarzen(self):
        if not self._log_zdarzen:
            return "=== AUTOR ===\nKacper Godlewski\nIndeks: 203251\n\n=== ZDARZENIA W TEJ TURZE ===\nBrak szczegolnych wydarzen.\n"
        wynik = "=== AUTOR ===\nKacper Godlewski\nIndeks: 203251\n\n=== ZDARZENIA W TEJ TURZE ===\n"
        for zdarzenie in self._log_zdarzen:
            wynik += f"- {zdarzenie}\n"
        return wynik

    def zapisz_do_pliku(self, nazwa_pliku):
        try:
            with open(nazwa_pliku, "w") as f:
                f.write(self.get_typ_swiata() + "\n")
                f.write(f"{self._N} {self._M}\n")
                zywe_organizmy = [org for org in self._organizmy if org.czy_zywy()]
                f.write(f"{len(zywe_organizmy)}\n")
                for org in zywe_organizmy:
                    f.write(org.zapisz_stan() + "\n")
            self.dodaj_zdarzenie("Zapisano stan świata.")
        except Exception as e:
            print("Błąd zapisu do pliku:", e)

    @staticmethod
    def wczytaj_swiat_z_pliku(nazwa_pliku):
        try:
            with open(nazwa_pliku, "r") as f:
                linie = f.readlines()

            typ_swiata = linie[0].strip()
            nowaN, nowaM = map(int, linie[1].split())
            liczba = int(linie[2])

            if typ_swiata == "prostokat":
                from src.swiat.plansze.swiat_prostokat import SwiatProstokat
                swiat = SwiatProstokat(nowaN, nowaM)
            elif typ_swiata == "szesciokat":
                from src.swiat.plansze.swiat_szesciokat import SwiatSzesciokat
                swiat = SwiatSzesciokat(nowaN, nowaM)
            else:
                raise ValueError(f"Nieznany typ świata: {typ_swiata}")

            swiat.czysc_plansze()
            swiat.inicjuj_rozmiar(nowaN, nowaM)

            for i in range(liczba):
                tokens = linie[i + 3].strip().split()
                gatunek = tokens[0]
                x, y = int(tokens[1]), int(tokens[2])
                wiek = int(tokens[3])
                nowy = None

                if gatunek == "Wilk":
                    from src.swiat.organizmy.zwierzeta.Wilk import Wilk
                    nowy = Wilk(swiat, x, y)
                elif gatunek == "Owca":
                    from src.swiat.organizmy.zwierzeta.Owca import Owca
                    nowy = Owca(swiat, x, y)
                elif gatunek == "Czlowiek":
                    from src.swiat.organizmy.zwierzeta.Czlowiek import Czlowiek
                    sila = int(tokens[4])
                    aktywne = int(tokens[5])
                    cooldown = int(tokens[6])
                    c = Czlowiek(swiat, x, y)
                    c.set_sila(sila)
                    c.set_wiek(wiek)
                    c.wczytaj_eliksir(aktywne, cooldown)
                    nowy = c
                elif gatunek == "Antylopa":
                    from src.swiat.organizmy.zwierzeta.Antylopa import Antylopa
                    nowy = Antylopa(swiat, x, y)
                elif gatunek == "Lis":
                    from src.swiat.organizmy.zwierzeta.Lis import Lis
                    nowy = Lis(swiat, x, y)
                elif gatunek == "Zolw":
                    from src.swiat.organizmy.zwierzeta.Zolw import Zolw
                    nowy = Zolw(swiat, x, y)
                elif gatunek == "BarszczSosnowskiego":
                    from src.swiat.organizmy.rosliny.BarszczSosnowskiego import BarszczSosnowskiego
                    nowy = BarszczSosnowskiego(swiat, x, y)
                elif gatunek == "Guarana":
                    from src.swiat.organizmy.rosliny.Guarana import Guarana
                    nowy = Guarana(swiat, x, y)
                elif gatunek == "Mlecz":
                    from src.swiat.organizmy.rosliny.Mlecz import Mlecz
                    nowy = Mlecz(swiat, x, y)
                elif gatunek == "Trawa":
                    from src.swiat.organizmy.rosliny.Trawa import Trawa
                    nowy = Trawa(swiat, x, y)
                elif gatunek == "WilczeJagody":
                    from src.swiat.organizmy.rosliny.WilczeJagody import WilczeJagody
                    nowy = WilczeJagody(swiat, x, y)

                if nowy is not None and nowy.czy_zwierze():
                    sila = int(tokens[4])
                    nowy.set_wiek(wiek)
                    nowy.set_sila(sila)
                    swiat.dodaj_organizm(nowy)
                elif nowy is not None:
                    nowy.set_wiek(wiek)
                    swiat.dodaj_organizm(nowy)

            swiat.dodaj_zdarzenie("Wczytano stan świata z pliku.")
            return swiat

        except Exception as e:
            print("Błąd wczytywania z pliku:", e)
            return None

    def czysc_plansze(self):
        for org in self._organizmy:
            org.usun()
        self._organizmy.clear()
        for y in range(self._M):
            for x in range(self._N):
                self._plansza[y][x] = None

    def inicjuj_rozmiar(self, nowaN, nowaM):
        self._N = nowaN
        self._M = nowaM
        self._plansza = [[None for _ in range(nowaN)] for _ in range(nowaM)]

    def get_czlowiek(self):
        for o in self._organizmy:
            from src.swiat.organizmy.zwierzeta.Czlowiek import Czlowiek
            if isinstance(o, Czlowiek):
                return o
        return None

    @abstractmethod
    def get_sasiady(self, x, y):
        pass

    @abstractmethod
    def rysuj(self, canvas):
        pass

    @abstractmethod
    def ruch_klawiszowy(self, klawisz: str, x):
        pass

    @abstractmethod
    def get_typ_swiata(self) -> str:
        pass
