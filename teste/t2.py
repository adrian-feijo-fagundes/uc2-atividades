import random
import tkinter as tk
import unicodedata
from pathlib import Path

import customtkinter as ctk

try:
    from PIL import Image, ImageOps, ImageTk
except ImportError:
    Image = None

ASSETS = Path(__file__).parent / "assets"

OUT = "#1a1208"
OURO = "#f2c230"
FUNDO = "#8c8c8c"

LUTADORES = [
    {"nome": "Tsun Chan", "fundo": "#2f7f93", "pele": "#e8b88a", "roupa": "#3e6fb0", "calca": "#2c4f86",
     "detalhe": "#1d2d55", "cabelo": "spiky", "cabelo_cor": "#10152a", "arma": "nenhuma",
     "forca": 6, "agil": 9, "defesa": 5},
    {"nome": "Kimera", "fundo": "#d9763a", "pele": "#e8b88a", "roupa": "#c0392b", "calca": "#2a2a2a",
     "detalhe": "#1a1a1a", "cabelo": "rabo", "cabelo_cor": "#1a1a1a", "arma": "adagas",
     "forca": 6, "agil": 9, "defesa": 4},
    {"nome": "Numana", "fundo": "#c9c9c9", "pele": "#b07a55", "roupa": "#ececec", "calca": "#d8d8d8",
     "detalhe": "#d33f3f", "cabelo": "longo", "cabelo_cor": "#2a1a12", "arma": "cajado",
     "forca": 5, "agil": 7, "defesa": 7},
    {"nome": "Dragão", "fundo": "#e3b98c", "pele": "#d9a679", "roupa": "#e88a1a", "calca": "#e88a1a",
     "detalhe": "#8a4a0a", "cabelo": "careca", "cabelo_cor": "#000000", "arma": "nunchaku", "nu": True,
     "forca": 8, "agil": 6, "defesa": 7},
    {"nome": "Redhell", "fundo": "#2f8f6a", "pele": "#c9a07a", "roupa": "#c0392b", "calca": "#a02a22",
     "detalhe": "#1f5f46", "cabelo": "elmo", "cabelo_cor": "#222222", "arma": "lanca",
     "forca": 9, "agil": 5, "defesa": 8},
    {"nome": "Sombra", "fundo": "#d0933f", "pele": "#e8b88a", "roupa": "#2b2b2b", "calca": "#1f1f1f",
     "detalhe": "#c0392b", "cabelo": "mascara", "cabelo_cor": "#111111", "arma": "katana",
     "forca": 7, "agil": 8, "defesa": 5},
]


def nome_arquivo(nome):
    base = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode()
    return base.lower().replace(" ", "_")


def clarear(cor, t=0.25):
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5))
    r, g, b = (round(v + (255 - v) * t) for v in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"


def desenhar_lutador(c, f, ox, oy, s, espelho=False, tag="fig"):
    d = -1 if espelho else 1

    def X(x):
        return ox + d * x * s

    def Y(y):
        return oy + y * s

    def ret(x1, y1, x2, y2, cor):
        c.create_rectangle(X(x1), Y(y1), X(x2), Y(y2), fill=cor, outline=OUT, tags=tag)

    def ov(x1, y1, x2, y2, cor, borda=OUT):
        c.create_oval(X(x1), Y(y1), X(x2), Y(y2), fill=cor, outline=borda, tags=tag)

    def pol(pts, cor):
        c.create_polygon([v for x, y in pts for v in (X(x), Y(y))], fill=cor, outline=OUT, tags=tag)

    def lin(pts, cor, larg):
        c.create_line([v for x, y in pts for v in (X(x), Y(y))], fill=cor,
                      width=max(1, round(larg * s)), capstyle="round", joinstyle="round", tags=tag)

    def arco(x1, y1, x2, y2, cor):
        c.create_arc(X(x1), Y(y1), X(x2), Y(y2), start=0, extent=180, style="chord",
                     fill=cor, outline=OUT, tags=tag)

    pele, cabelo = f["pele"], f["cabelo_cor"]
    nu = f.get("nu", False)
    modelo = f["cabelo"]

    if modelo == "longo":
        pol([(-20, 30), (20, 30), (27, 112), (-27, 112)], cabelo)

    ret(-22, 130, -4, 192, f["calca"])
    ret(4, 130, 22, 192, f["calca"])
    ret(-26, 190, -2, 200, "#2a1a0f")
    ret(2, 190, 26, 200, "#2a1a0f")

    ret(-24, 60, 24, 132, pele if nu else f["roupa"])
    if nu:
        ov(-7, 78, 7, 92, "#222222", "#222222")
        for yy in (98, 106, 114):
            lin([(-8, yy), (8, yy)], "#b88a5f", 2)
    else:
        lin([(0, 60), (0, 122)], f["detalhe"], 3)
    ret(-24, 122, 24, 134, f["detalhe"])

    manga = pele if nu else f["roupa"]
    ret(-38, 64, -24, 122, manga)
    ret(24, 64, 38, 122, manga)
    ov(-40, 118, -22, 134, pele)
    ov(22, 118, 40, 134, pele)

    ov(-14, 22, 14, 60, pele)
    ov(-8, 38, -4, 42, OUT, OUT)
    ov(4, 38, 8, 42, OUT, OUT)

    if modelo == "careca":
        ov(-7, 26, -2, 31, "#f5dcc0", "#f5dcc0")
    elif modelo == "spiky":
        pol([(-15, 36), (-17, 16), (-8, 24), (-5, 6), (1, 22), (7, 4), (10, 22), (18, 14), (15, 36)], cabelo)
    elif modelo == "rabo":
        arco(-15, 18, 15, 52, cabelo)
        lin([(12, 30), (36, 50), (34, 72)], cabelo, 7)
    elif modelo == "longo":
        arco(-15, 18, 15, 52, cabelo)
    elif modelo == "elmo":
        arco(-16, 16, 16, 54, f["roupa"])
        pol([(-12, 28), (-32, 2), (-20, 32)], f["detalhe"])
        pol([(12, 28), (32, 2), (20, 32)], f["detalhe"])
        ret(-14, 48, 14, 60, f["detalhe"])
    elif modelo == "mascara":
        ret(-14, 46, 14, 60, f["roupa"])
        ret(-15, 28, 15, 35, f["detalhe"])
        pol([(14, 30), (36, 36), (30, 46), (14, 36)], f["detalhe"])

    arma = f["arma"]
    if arma == "nunchaku":
        lin([(-46, 120), (-52, 66)], "#7a4a22", 6)
        lin([(46, 120), (52, 66)], "#7a4a22", 6)
        lin([(-52, 66), (-40, 30), (0, 22), (40, 30), (52, 66)], "#cfcfcf", 2)
    elif arma == "lanca":
        lin([(50, 22), (50, 198)], "#7a4a22", 4)
        pol([(50, 0), (43, 24), (50, 20), (57, 24)], "#d7dbe6")
    elif arma == "katana":
        lin([(34, 120), (62, 34)], "#e8ecf4", 4)
        lin([(28, 114), (42, 122)], OURO, 4)
    elif arma == "adagas":
        lin([(-31, 126), (-44, 96)], "#e8ecf4", 3)
        lin([(31, 126), (44, 96)], "#e8ecf4", 3)
    elif arma == "cajado":
        lin([(-46, 24), (-46, 198)], "#7a4a22", 5)
        ov(-54, 10, -38, 28, "#f0a020")


def chama(c, x, base, w, h):
    pts = [(0, 0), (0.2, -0.5), (0.35, -0.3), (0.5, -1), (0.65, -0.35), (0.8, -0.55), (1, 0)]
    c.create_polygon([v for px, py in pts for v in (x + px * w, base + py * h)], fill="#f0a020", outline="")
    pts = [(0.25, 0), (0.4, -0.35), (0.5, -0.6), (0.62, -0.3), (0.75, 0)]
    c.create_polygon([v for px, py in pts for v in (x + px * w, base + py * h)], fill="#ffd23f", outline="")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Escolha seu lutador")
        self.geometry("900x550")
        self.resizable(False, False)
        self.configure(fg_color="#2a2a2a")

        self.jogador = 3
        self.oponente = 4
        self.imgs = {}

        self.tela = tk.Canvas(self, width=900, height=470, bg=FUNDO, highlightthickness=0)
        self.tela.pack()

        barra = ctk.CTkFrame(self, fg_color="transparent")
        barra.pack(pady=(10, 0))
        ctk.CTkButton(barra, text="Sortear oponente", width=160, fg_color="#1f6f8b",
                      hover_color="#2a8aa8", command=self.sortear).pack(side="left", padx=8)
        ctk.CTkButton(barra, text="Lutar!", width=160, fg_color="#c0392b",
                      hover_color="#e04a3a", font=("Arial", 14, "bold"), command=self.lutar).pack(side="left", padx=8)
        ctk.CTkLabel(self, text="Clique para escolher seu lutador. Clique direito escolhe o oponente.",
                     font=("Arial", 12), text_color="#cfcfcf").pack(pady=(8, 0))

        self.redesenhar()

    def imagem(self, f, tam, espelho):
        chave = (f["nome"], tam, espelho)
        if chave not in self.imgs:
            img = None
            arq = ASSETS / f"{nome_arquivo(f['nome'])}.png"
            if Image and arq.exists():
                try:
                    im = Image.open(arq).convert("RGBA").resize((tam, tam), Image.LANCZOS)
                    if espelho:
                        im = ImageOps.mirror(im)
                    img = ImageTk.PhotoImage(im)
                except OSError:
                    img = None
            self.imgs[chave] = img
        return self.imgs[chave]

    def escolher(self, i):
        self.jogador = i
        if self.oponente == i:
            self.oponente = random.choice([k for k in range(len(LUTADORES)) if k != i])
        self.redesenhar()

    def definir_oponente(self, i):
        if i != self.jogador:
            self.oponente = i
            self.redesenhar()

    def sortear(self):
        self.oponente = random.choice([k for k in range(len(LUTADORES)) if k != self.jogador])
        self.redesenhar()

    def redesenhar(self):
        c = self.tela
        c.delete("all")
        c.create_oval(-90, -90, 90, 90, fill="#7a7a7a", outline="")
        c.create_oval(810, -90, 990, 90, fill="#7a7a7a", outline="")
        c.create_oval(-60, 250, 130, 440, fill="#848484", outline="")
        c.create_oval(770, 250, 960, 440, fill="#848484", outline="")
        for x, w, h in ((0, 70, 110), (55, 60, 80), (790, 60, 80), (830, 70, 110)):
            chama(c, x, 345, w, h)

        self.painel(125, self.jogador, False)
        self.painel(775, self.oponente, True)

        c.create_text(452, 34, text="ESCOLHA SEU LUTADOR!", font=("Arial", 22, "bold"), fill="#5a3a00")
        c.create_text(450, 32, text="ESCOLHA SEU LUTADOR!", font=("Arial", 22, "bold"), fill=OURO)

        cw, ph, plh, gap = 110, 112, 18, 10
        x_ini, y_ini = 275, 62
        for i, f in enumerate(LUTADORES):
            x0 = x_ini + (i % 3) * (cw + gap)
            y0 = y_ini + (i // 3) * (ph + plh + gap)
            tag = f"card{i}"
            c.create_rectangle(x0, y0, x0 + cw, y0 + ph, fill=f["fundo"], outline="", tags=tag)
            c.create_oval(x0 + 15, y0 + 8, x0 + cw - 15, y0 + 98, fill=clarear(f["fundo"], 0.3), outline="", tags=tag)
            img = self.imagem(f, 110, False)
            if img:
                c.create_image(x0 + cw / 2, y0 + ph, image=img, anchor="s", tags=tag)
            else:
                desenhar_lutador(c, f, x0 + cw / 2, y0 + 8, 0.5, False, tag)
            c.create_rectangle(x0, y0 + ph, x0 + cw, y0 + ph + plh, fill=OURO, outline="", tags=tag)
            c.create_text(x0 + cw / 2, y0 + ph + plh / 2, text=f["nome"].upper(), font=("Arial", 9, "bold"),
                          fill=OUT, tags=tag)
            borda, larg = OURO, 3
            if i == self.jogador:
                borda, larg = "#ffffff", 4
            elif i == self.oponente:
                borda, larg = "#e03a3a", 4
            c.create_rectangle(x0, y0, x0 + cw, y0 + ph + plh, fill="", outline=borda, width=larg, tags=tag)
            if i in (self.jogador, self.oponente):
                voce = i == self.jogador
                larg_tag = 36 if voce else 64
                c.create_rectangle(x0 + 3, y0 + 3, x0 + 3 + larg_tag, y0 + 17, fill="#ffffff" if voce else "#e03a3a",
                                   outline="", tags=tag)
                c.create_text(x0 + 3 + larg_tag / 2, y0 + 10, text="VOCÊ" if voce else "OPONENTE", font=("Arial", 8, "bold"),
                              fill=OUT if voce else "#ffffff", tags=tag)
            c.tag_bind(tag, "<Button-1>", lambda e, i=i: self.escolher(i))
            c.tag_bind(tag, "<Button-3>", lambda e, i=i: self.definir_oponente(i))
            c.tag_bind(tag, "<Button-2>", lambda e, i=i: self.definir_oponente(i))
            c.tag_bind(tag, "<Enter>", lambda e: c.configure(cursor="hand2"))
            c.tag_bind(tag, "<Leave>", lambda e: c.configure(cursor=""))

        a, b = LUTADORES[self.jogador], LUTADORES[self.oponente]
        for r, (rotulo, chave) in enumerate((("FORÇA", "forca"), ("AGILIDADE", "agil"), ("DEFESA", "defesa"))):
            y = 372 + r * 26
            c.create_text(450, y, text=rotulo, font=("Arial", 10, "bold"), fill="#2a1a0f")
            c.create_rectangle(405 - a[chave] * 10, y - 6, 405, y + 6, fill=OURO, outline=OUT)
            c.create_rectangle(495, y - 6, 495 + b[chave] * 10, y + 6, fill="#d9453a", outline=OUT)

    def painel(self, cx, i, espelho):
        c = self.tela
        f = LUTADORES[i]
        img = self.imagem(f, 250, espelho)
        if img:
            c.create_image(cx, 328, image=img, anchor="s")
        else:
            desenhar_lutador(c, f, cx, 95, 1.15, espelho)
        c.create_rectangle(cx - 100, 326, cx + 100, 346, fill="#5a5a5a", outline=OUT)
        c.create_rectangle(cx - 80, 346, cx + 80, 360, fill="#484848", outline=OUT)
        c.create_text(cx + 2, 400, text=f["nome"].upper(), font=("Arial", 24, "bold"), fill="#5a3a00")
        c.create_text(cx, 398, text=f["nome"].upper(), font=("Arial", 24, "bold"), fill="#f2a900")

    def lutar(self):
        lut = [LUTADORES[self.jogador], LUTADORES[self.oponente]]
        vida = [100, 100]
        a, b = lut
        if a["agil"] != b["agil"]:
            turno = 0 if a["agil"] > b["agil"] else 1
        else:
            turno = random.randint(0, 1)
        linhas = []
        while min(vida) > 0:
            atq, dfs = lut[turno], lut[1 - turno]
            if random.random() < dfs["agil"] * 0.03:
                linhas.append(f"{atq['nome']} ataca, mas {dfs['nome']} desvia.")
            else:
                dano = max(3, atq["forca"] * 2 + random.randint(0, 8) - dfs["defesa"])
                vida[1 - turno] = max(0, vida[1 - turno] - dano)
                linhas.append(f"{atq['nome']} causa {dano} de dano em {dfs['nome']} ({vida[1 - turno]}/100).")
            turno = 1 - turno
        vencedor = lut[0] if vida[1] == 0 else lut[1]

        jan = ctk.CTkToplevel(self)
        jan.title("Resultado da luta")
        jan.geometry("460x400")
        jan.configure(fg_color="#2a2a2a")
        jan.transient(self)
        jan.after(150, jan.focus)
        ctk.CTkLabel(jan, text=f"{vencedor['nome'].upper()} VENCEU!", font=("Arial", 22, "bold"),
                     text_color=OURO).pack(pady=(16, 8))
        caixa = ctk.CTkTextbox(jan, width=420, height=290, font=("Arial", 13))
        caixa.pack(padx=20)
        caixa.insert("end", "\n".join(linhas))
        caixa.configure(state="disabled")


if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    App().mainloop()