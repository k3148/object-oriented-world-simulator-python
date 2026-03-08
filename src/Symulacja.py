import tkinter as tk
from tkinter import messagebox
import tkinter.filedialog as fd
import random
from src.swiat.plansze.swiat_prostokat import SwiatProstokat
from src.swiat.plansze.swiat_szesciokat import SwiatSzesciokat
from src.swiat.organizmy.zwierzeta.Czlowiek import Czlowiek
from src.swiat.organizmy.zwierzeta.Wilk import Wilk
from src.swiat.organizmy.zwierzeta.Owca import Owca
from src.swiat.organizmy.zwierzeta.Lis import Lis
from src.swiat.organizmy.zwierzeta.Zolw import Zolw
from src.swiat.organizmy.zwierzeta.Antylopa import Antylopa
from src.swiat.organizmy.rosliny.Trawa import Trawa
from src.swiat.organizmy.rosliny.Mlecz import Mlecz
from src.swiat.organizmy.rosliny.Guarana import Guarana
from src.swiat.organizmy.rosliny.WilczeJagody import WilczeJagody
from src.swiat.organizmy.rosliny.BarszczSosnowskiego import BarszczSosnowskiego


class Interfejs:
    def __init__(self, root):
        self.root = root
        self.typ_planszy = tk.StringVar(value="prostokat")
        self.start_login()

    def start_login(self):
        f = tk.Frame(self.root)
        f.pack(padx=10, pady=10)

        tk.Label(f, text="Szerokość:").grid(row=0, column=0)
        self.e_w = tk.Entry(f); self.e_w.grid(row=0, column=1)
        tk.Label(f, text="Wysokość:").grid(row=1, column=0)
        self.e_h = tk.Entry(f); self.e_h.grid(row=1, column=1)

        tk.Label(f, text="Typ planszy:").grid(row=2, column=0)
        tk.Radiobutton(f, text="Prostokątna", variable=self.typ_planszy, value="prostokat").grid(row=2, column=1)
        tk.Radiobutton(f, text="Sześciokątna", variable=self.typ_planszy, value="szesciokat").grid(row=3, column=1)

        tk.Button(f, text="Start", command=lambda: self.start_sim(f)).grid(row=4, column=0, columnspan=2, pady=10)

    def start_sim(self, frame):
        try:
            w = int(self.e_w.get()); h = int(self.e_h.get())
        except:
            return messagebox.showerror("Błąd", "Niepoprawne wymiary!")

        if self.typ_planszy.get()=="prostokat":
            self.swiat = SwiatProstokat(w, h)
        else:
            self.swiat = SwiatSzesciokat(w, h)

        self.czlowiek = Czlowiek(self.swiat, w//2, h//2)
        self.swiat.dodaj_organizm(self.czlowiek)

        self.generujLosoweOrganizmy(w, h)

        frame.destroy()
        self.symulacjaGUI()

    def generujLosoweOrganizmy(self, w, h):
        il = (w+h)//2
        klasy = [Wilk, Owca, Lis, Zolw, Antylopa, Trawa, Mlecz, Guarana, WilczeJagody, BarszczSosnowskiego]
        for _ in range(il):
            x,y = random.randrange(w), random.randrange(h)
            if self.swiat.get_organizm(x,y) or (x==w//2 and y==h//2):
                continue
            cls = random.choice(klasy)
            self.swiat.dodaj_organizm(cls(self.swiat, x, y))

    def symulacjaGUI(self):
        self.canvas = tk.Canvas(self.root, bg="#000000")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        self.log_text = tk.Text(self.root, height=8, state=tk.DISABLED)
        self.log_text.pack(fill=tk.X)

        menu = tk.Frame(self.root)
        menu.pack(fill=tk.X)
        tk.Button(menu, text="Następna tura", command=self.wykonajTure).pack(side=tk.LEFT)
        tk.Button(menu, text="Zapisz", command=self.zapisz).pack(side=tk.LEFT)
        tk.Button(menu, text="Wczytaj", command=self.wczytaj).pack(side=tk.LEFT)
        tk.Button(menu, text="Wyjdź", command=self.root.quit).pack(side=tk.RIGHT)

        self.root.bind("<Key>", self.on_key)
        self.rysujSwiat()

    def rysujSwiat(self):
        self.canvas.delete("all")
        self.swiat.rysuj(self.canvas)

    def wykonajTure(self):
        self.swiat.wykonaj_ture()
        self.rysujSwiat()

        log = self.swiat.wypisz_log_zdarzen()
        self.swiat.wyczysc_log_zdarzen()

        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete("1.0", tk.END)
        self.log_text.insert(tk.END, log)
        self.log_text.config(state=tk.DISABLED)

    def zapisz(self):
        nazwa_pliku = fd.asksaveasfilename(defaultextension=".txt",
                                           filetypes=[("Pliki tekstowe", "*.txt")])
        if not nazwa_pliku:
            return
        try:
            self.swiat.zapisz_do_pliku(nazwa_pliku)
            messagebox.showinfo("Zapis", "Stan świata został zapisany.")
        except Exception as e:
            messagebox.showerror("Błąd zapisu", str(e))
    def wczytaj(self):
        nazwa_pliku = fd.askopenfilename(filetypes=[("Pliki tekstowe", "*.txt")])
        if not nazwa_pliku:
            return
        nowy_swiat = self.swiat.wczytaj_swiat_z_pliku(nazwa_pliku)
        if nowy_swiat is None:
            messagebox.showerror("Błąd wczytywania", "Nie udało się wczytać świata.")
            return
        self.swiat = nowy_swiat
        self.czlowiek = self.swiat.get_czlowiek()
        self.rysujSwiat()
        messagebox.showinfo("Wczytano", "Stan świata został wczytany.")
    def on_key(self, e):
        if e.keysym == 'space':
            self.wykonajTure()
            return
        c = e.char.lower()
        if c == 'r':
            self.czlowiek.aktywuj_eliksir()
            return

        x = self.czlowiek.get_x();
        dx, dy = self.swiat.ruch_klawiszowy(c, x)
        self.czlowiek.ustaw_kierunek(dx, dy)

    def run(self):
        self.root.mainloop()

    def on_canvas_click(self, event):
        if isinstance(self.swiat, SwiatSzesciokat):
            wynik = self.swiat.klik_na_pole(event.x, event.y, self.canvas)
            if not wynik:
                return
            x, y = wynik
        else:
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            cols, rows = self.swiat.get_szerokosc(), self.swiat.get_wysokosc()
            cell_w = canvas_width // cols
            cell_h = canvas_height // rows
            x = event.x // cell_w
            y = event.y // cell_h

        org = self.swiat.get_organizm(x, y)
        if org:
            wynik = messagebox.askyesno("Pole zajęte",
                                        f"To pole jest już zajęte przez {org.__class__.__name__}.\nCzy chcesz usunąć ten organizm?")
            if wynik:
                self.swiat.usun_z_planszy(org)
                if org in self.swiat._organizmy:
                    self.swiat._organizmy.remove(org)
                self.rysujSwiat()
            return

        self.wybierz_organizm_okno(x, y)

    def wybierz_organizm_okno(self, x, y):
        okno = tk.Toplevel(self.root)
        okno.title("Wybierz organizm")
        klasy = [
            ("Wilk", Wilk),
            ("Owca", Owca),
            ("Lis", Lis),
            ("Zolw", Zolw),
            ("Antylopa", Antylopa),
            ("Trawa", Trawa),
            ("Mlecz", Mlecz),
            ("Guarana", Guarana),
            ("Wilcze Jagody", WilczeJagody),
            ("Barszcz Sosnowskiego", BarszczSosnowskiego)
        ]

        tk.Label(okno, text="Wybierz organizm do dodania:").pack(pady=5)
        lista = tk.Listbox(okno, height=10, width=30)
        lista.pack(padx=10, pady=5)

        for nazwa, _ in klasy:
            lista.insert(tk.END, nazwa)

        def dodaj():
            idx = lista.curselection()
            if not idx:
                return
            _, klasa = klasy[idx[0]]
            self.swiat.dodaj_organizm(klasa(self.swiat, x, y))
            self.rysujSwiat()
            okno.destroy()

        tk.Button(okno, text="Dodaj", command=dodaj).pack(pady=5)


if __name__=="__main__":
    root = tk.Tk()
    root.geometry("800x600")
    Interfejs(root).run()
