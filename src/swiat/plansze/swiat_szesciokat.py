from src.swiat.Swiat import Swiat
import math


class SwiatSzesciokat(Swiat):
    def __init__(self, szerokosc, wysokosc):
        super().__init__(szerokosc, wysokosc)

    def get_sasiady(self, x, y):
        if x % 2 == 0:
            kierunki = [
                (x - 1, y),
                (x + 1, y),
                (x - 1, y - 1),
                (x, y - 1),
                (x - 1, y + 1),
                (x, y + 1)
            ]
        else:
            kierunki = [
                (x - 1, y),
                (x + 1, y),
                (x, y - 1),
                (x + 1, y - 1),
                (x, y + 1),
                (x + 1, y + 1)
            ]

        sasiedzi = []
        for nx, ny in kierunki:
            if self.is_w_polu(nx, ny):
                sasiedzi.append((nx, ny))

        return sasiedzi

    def rysuj_szesciookat(self, canvas, cx, cy, size, kolor):
        points = []
        for i in range(6):
            angle = math.radians(60 * i)
            x = cx + size * math.cos(angle)
            y = cy + size * math.sin(angle)
            points.extend([x, y])
        canvas.create_polygon(points, fill=kolor, outline="gray")

    def rysuj(self, canvas):
        canvas.update_idletasks()
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()

        w = self.get_szerokosc()
        h = self.get_wysokosc()

        dx = canvas_width / (w * 3 / 4 + 1 / 4)
        dy = canvas_height / (h + 0.5)
        cell_size = min(dx * 2 / 3, dy / math.sqrt(3))

        dx = cell_size * 3 / 2
        dy = cell_size * math.sqrt(3)

        total_width = dx * (w - 1) + cell_size
        total_height = dy * h

        offset_x = (canvas_width - total_width) / 2
        offset_y = (canvas_height - total_height) / 2

        for y in range(h):
            for x in range(w):
                px = offset_x + x * dx
                py = offset_y + y * dy
                if x % 2 == 1:
                    py += dy / 2

                org = self.get_organizm(x, y)
                kolor = org.get_color_hex() if org and org.czy_zywy() else "#8B4513"
                self.rysuj_szesciookat(canvas, px, py, cell_size, kolor)

    def klik_na_pole(self, click_x, click_y, canvas):
        canvas_width = canvas.winfo_width()
        canvas_height = canvas.winfo_height()

        w = self.get_szerokosc()
        h = self.get_wysokosc()

        dx = canvas_width / (w * 3 / 4 + 1 / 4)
        dy = canvas_height / (h + 0.5)
        cell_size = min(dx * 2 / 3, dy / math.sqrt(3))

        dx = cell_size * 3 / 2
        dy = cell_size * math.sqrt(3)

        offset_x = (canvas_width - dx * (w - 1) - cell_size) / 2
        offset_y = (canvas_height - dy * h) / 2

        for y in range(h):
            for x in range(w):
                px = offset_x + x * dx
                py = offset_y + y * dy
                if x % 2 == 1:
                    py += dy / 2

                dist = math.sqrt((click_x - px) ** 2 + (click_y - py) ** 2)
                if dist <= cell_size:
                    return x, y

        return None

    def ruch_klawiszowy(self, klawisz: str, x):
        if x % 2 == 0:
            kierunki = {
                'q': (-1, -1),
                'w': (0, -1),
                'e': (1, -1),
                'd': (1, 0),
                's': (0, 1),
                'a': (-1, 0),
            }
        else:
            kierunki = {
                'q': (-1, 0),
                'w': (0, -1),
                'e': (1, 0),
                'd': (1, 1),
                's': (0, 1),
                'a': (-1, 1),
            }

        return kierunki.get(klawisz, (0, 0))

    def get_typ_swiata(self) -> str:
        return "szesciokat"


