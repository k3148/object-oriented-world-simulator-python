from src.swiat.Swiat import Swiat

class SwiatProstokat(Swiat):
    def __init__(self, szerokosc, wysokosc):
        super().__init__(szerokosc, wysokosc)

    def get_sasiady(self, x, y):
        potencjalni = [
            (x, y-1),
            (x, y+1),
            (x-1, y),
            (x+1, y),
        ]
        sasiedzi = []
        for nx, ny in potencjalni:
            if self.is_w_polu(nx, ny):
                sasiedzi.append((nx, ny))
        return sasiedzi

    def rysuj(self, canvas):
        canvas_width = int(canvas.winfo_width())
        canvas_height = int(canvas.winfo_height())
        cell_w = canvas_width / self._N
        cell_h = canvas_height / self._M

        for x in range(self._N):
            for y in range(self._M):
                org = self.get_organizm(x, y)
                if org and org.czy_zywy():
                    color = org.get_color_hex()
                else:
                    color = "#8B4513"
                canvas.create_rectangle(
                    x * cell_w, y * cell_h,
                    (x + 1) * cell_w, (y + 1) * cell_h,
                    fill=color, outline="black"
                )

    def ruch_klawiszowy(self, klawisz: str, x):
        kierunki = {
            'w': (0, -1),
            's': (0, 1),
            'a': (-1, 0),
            'd': (1, 0)
        }
        return kierunki.get(klawisz, (0, 0))

    def get_typ_swiata(self) -> str:
        return "prostokat"
