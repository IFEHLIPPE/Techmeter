#!/usr/bin/env python3
"""Diagrama de ligação do TM-Smart, com a régua vista como na placa (tampa aberta).

Ordem física dos bornes, da esquerda para a direita, como serigrafado na placa:
ALARME · ALARME · OUT · IN · RS485 · (sem nome) · POWER.
A numeração e a polaridade vêm do manual do TM-Smart (bornes 1 a 12), que na placa
correm da direita para a esquerda.

Uso:  python documentos/manuais/tm-smart/diagrama_ligacao.py
Saída: documentos/manuais/tm-smart/imagens/diagrama-ligacao.png
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
FONTES = RAIZ / "modelos/manual-tecnico/assets/fontes"
SAIDA = AQUI / "imagens/diagrama-ligacao.png"

INK, TXT, SOFT, LINHA = "#14204a", "#333c4f", "#667085", "#c9d2df"
VERM, AZUL, PRETO = "#d01f1f", "#1b46a0", "#1b1d22"
VERDE_PCB, AMARELO_V = "#1f7a45", "#fff3c4"


def mont(t, peso=800):
    f = ImageFont.truetype(str(FONTES / "Montserrat[wght].ttf"), t)
    f.set_variation_by_axes([peso])
    return f


def lato(t, negrito=False):
    return ImageFont.truetype(str(FONTES / ("Lato-Bold.ttf" if negrito else "Lato-Regular.ttf")), t)


# bornes na ordem física (esquerda -> direita): (nº no manual, sinal, cor do fio)
BORNES = [
    (12, "C", "#7a8394"), (11, "NA", "#7a8394"),
    (10, "C", "#e07b00"), (9, "NA", "#e07b00"),
    (8, "−", PRETO), (7, "+", VERM),
    (6, "mA", AZUL),
    (5, "B", "#7b3fb0"), (4, "A", "#0f8f8f"),
    (3, "—", None),
    (2, "−", PRETO), (1, "+", VERM),
]
# grupos como estão escritos na placa: (texto, primeiro índice, último índice)
GRUPOS_PLACA = [("ALARME", 0, 1), ("ALARME", 2, 3), ("OUT", 4, 5), ("IN", 6, 6), ("RS485", 7, 8), ("", 9, 9), ("POWER", 10, 11)]
# o que ligar em cada grupo: (título, linhas, primeiro, último)
DESTINOS = [
    ("ALARME 2", ["Contato NA", "sem polaridade", "→ CLP, relé", "ou sinaleiro"], 0, 1),
    ("ALARME 1", ["Contato NA", "sem polaridade", "→ CLP, relé", "ou sinaleiro"], 2, 3),
    ("SAÍDA 4-20 mA", ["Retransmissão", "passiva: o CLP", "alimenta o laço"], 4, 5),
    ("ENTRADA", ["Sinal do", "transmissor", "4-20 mA"], 6, 6),
    ("RS485", ["Modbus RTU", "A com A, B com B", "terminação", "120 Ω no fim"], 7, 8),
    ("LIVRE", ["Sem", "ligação"], 9, 9),
    ("FONTE", ["24 Vcc", "+ no 1", "− no 2"], 10, 11),
]

W, H = 2600, 1700
X0, PASSO = 230, 196            # centro do primeiro borne e distância entre bornes
Y_REGUA = 420


def cx(i):
    return X0 + i * PASSO


def main():
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)

    # título
    d.text((120, 70), "TM-Smart · Diagrama de ligação", font=mont(64), fill=INK)
    d.text((120, 158), "Régua de bornes vista com a tampa aberta, na mesma ordem da placa.", font=lato(38), fill=SOFT)
    d.rectangle([120, 226, 300, 234], fill=VERM)

    # faixa verde com os nomes como estão serigrafados na placa
    xa, xb = cx(0) - 110, cx(11) + 110
    d.rounded_rectangle([xa, Y_REGUA - 120, xb, Y_REGUA - 44], radius=18, fill=VERDE_PCB)
    for txt, i, j in GRUPOS_PLACA:
        if txt:
            d.text(((cx(i) + cx(j)) / 2, Y_REGUA - 82), txt, font=mont(40, 700), fill="white", anchor="mm")
    # corpo da régua e parafusos
    d.rounded_rectangle([xa, Y_REGUA - 40, xb, Y_REGUA + 120], radius=14, fill="#8fd19e", outline="#3f8f55", width=4)
    for i, (n, sinal, cor) in enumerate(BORNES):
        x = cx(i)
        d.ellipse([x - 58, Y_REGUA - 18, x + 58, Y_REGUA + 98], fill="#e9edf2", outline="#5b6472", width=5)
        d.line([(x - 40, Y_REGUA + 58), (x + 40, Y_REGUA + 22)], fill="#5b6472", width=10)
        d.text((x, Y_REGUA + 170), sinal, font=mont(44), fill=INK, anchor="mm")
        d.text((x, Y_REGUA + 225), f"borne {n}", font=lato(30), fill=SOFT, anchor="mm")

    # fios e caixas de destino
    y_fio0, y_cx = Y_REGUA + 260, 1060
    for titulo, linhas, i, j in DESTINOS:
        for k in range(i, j + 1):
            cor = BORNES[k][2]
            x = cx(k)
            if cor:
                d.line([(x, y_fio0), (x, y_cx)], fill=cor, width=12)
                d.ellipse([x - 14, y_fio0 - 14, x + 14, y_fio0 + 14], fill=cor)
            else:
                d.line([(x, y_fio0), (x, y_cx)], fill=LINHA, width=6)
        bx0 = cx(i) - PASSO / 2 + 10
        bx1 = cx(j) + PASSO / 2 - 10
        livre = titulo == "LIVRE"
        d.rounded_rectangle([bx0, y_cx, bx1, y_cx + 360], radius=22,
                            fill="#f6f8fb" if livre else "#eef2f8", outline=LINHA if livre else INK, width=4)
        d.text(((bx0 + bx1) / 2, y_cx + 56), titulo, font=mont(36 if j > i else 30), fill=SOFT if livre else INK, anchor="mm")
        for k, ln in enumerate(linhas):
            d.text(((bx0 + bx1) / 2, y_cx + 120 + k * 52), ln, font=lato(31 if j > i else 29), fill=TXT, anchor="mm")

    # observações e pendências
    y = 1480
    d.text((120, y), "Faça as ligações com o equipamento desligado. Cabos de sinal longe dos cabos de potência.",
           font=lato(34, True), fill=INK)
    aviso = ("VALIDAR: numeração e polaridade tiradas do manual (bornes 1 a 12, da direita para a esquerda na placa); "
             "conferir na placa. Alimentação: a placa diz 24 Vcc, o manual 12 a 36 Vcc.")
    f = lato(30)
    linhas, atual = [], ""
    for p in aviso.split(" "):
        teste = (atual + " " + p).strip()
        if d.textlength(teste, font=f) > W - 280:
            linhas.append(atual); atual = p
        else:
            atual = teste
    linhas.append(atual)
    d.rounded_rectangle([110, y + 56, W - 110, y + 70 + 44 * len(linhas)], radius=10, fill=AMARELO_V)
    for k, ln in enumerate(linhas):
        d.text((130, y + 64 + k * 44), ln, font=f, fill="#7a5200")

    SAIDA.parent.mkdir(exist_ok=True)
    im.save(SAIDA, optimize=True)
    print("ok", SAIDA)


if __name__ == "__main__":
    main()
