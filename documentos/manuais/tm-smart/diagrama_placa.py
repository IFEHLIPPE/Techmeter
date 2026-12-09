#!/usr/bin/env python3
"""Diagrama da placa do TM-Smart: foto com as partes numeradas + caminho do sinal em blocos.

As funções vêm do manual do TM-Smart (conteudo.html). A posição de cada parte é
identificada pela foto e pelas trilhas até os bornes; os códigos dos chips não são
legíveis, por isso nenhum componente é citado por modelo, exceto o módulo Bluetooth
(HLK-B40, impresso nele).

Uso:  python documentos/manuais/tm-smart/diagrama_placa.py
Saída: documentos/manuais/tm-smart/imagens/diagrama-placa.png
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).resolve().parent
FONTES = AQUI.parents[2] / "modelos/manual-tecnico/assets/fontes"
FOTO = AQUI / "imagens/placa-tm-smart.jpg"
SAIDA = AQUI / "imagens/diagrama-placa.png"

INK, TXT, SOFT, LINHA = "#14204a", "#333c4f", "#667085", "#c9d2df"
VERM, AZUL, FUNDO = "#d01f1f", "#1b46a0", "#eef2f8"


def mont(t, peso=800):
    f = ImageFont.truetype(str(FONTES / "Montserrat[wght].ttf"), t)
    f.set_variation_by_axes([peso])
    return f


def lato(t, negrito=False):
    return ImageFont.truetype(str(FONTES / ("Lato-Bold.ttf" if negrito else "Lato-Regular.ttf")), t)


# marcadores na foto original (1431 x 1600): número -> (x, y)
MARCAS = {
    1: (1180, 610),   # fonte: capacitores, bobina e reguladores
    2: (640, 560),    # entrada e saída 4-20 mA
    3: (895, 1045),   # microcontrolador
    4: (455, 900),    # conector do display
    5: (790, 650),    # comunicação RS485
    6: (910, 1290),   # Bluetooth
    7: (290, 640),    # alarmes (photoMOS)
    8: (1125, 1330),  # memória (provável)
}

# blocos do caminho do sinal: número, título, linhas, (x, y) do canto, largura
BLOCOS = {
    "power": (1, "Fonte", ["POWER 24 Vcc → regulador", "chaveado → tensão baixa", "para toda a eletrônica"]),
    "in": (2, "Entrada 4-20 mA", ["IN: a corrente passa num", "resistor de precisão e", "vira tensão → A/D"]),
    "mcu": (3, "Microcontrolador", ["• lê o A/D e aplica a calibração", "  de 3 pontos (4, 12 e 20 mA)",
                                    "• converte para a unidade:", "  VAL 4MA e VAL 20MA",
                                    "• filtro e totalizador", "• compara com os setpoints",
                                    "• detecta MALHA ABERTA", "  e SINAL ALTO"]),
    "mem": (8, "Memória", ["guarda a configuração", "(provável)"]),
    "disp": (4, "Display", ["ligado pelo cabo flat"]),
    "out": (2, "Saída 4-20 mA", ["OUT: retransmissão", "passiva, laço alimentado", "pelo CLP"]),
    "alm": (7, "Alarmes 1 e 2", ["ALARME: photoMOS NA,", "isolados, sem polaridade"]),
    "485": (5, "RS485", ["Modbus RTU escravo", "A e B · 8N1"]),
    "ble": (6, "Bluetooth", ["módulo HLK-B40,", "mesmo mapa Modbus"]),
}


def caixa(d, x, y, w, num, titulo, linhas, destaque=False):
    h = 128 + 44 * len(linhas)
    d.rounded_rectangle([x, y, x + w, y + h], radius=20, fill="white" if not destaque else FUNDO,
                        outline=INK if destaque else LINHA, width=5 if destaque else 4)
    d.ellipse([x + 22, y + 20, x + 80, y + 78], fill=VERM)
    d.text((x + 51, y + 49), str(num), font=mont(32), fill="white", anchor="mm")
    d.text((x + 98, y + 49), titulo, font=mont(36), fill=INK, anchor="lm")
    for k, ln in enumerate(linhas):
        d.text((x + 30, y + 100 + 44 * k), ln, font=lato(32), fill=TXT)
    return (x, y, x + w, y + h)


def seta(d, p1, p2, cor=AZUL, dupla=False):
    import math
    d.line([p1, p2], fill=cor, width=8)
    for a, b in ((p1, p2), (p2, p1)) if dupla else ((p1, p2),):
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        t, l = 30, 16
        d.polygon([b, (b[0] - t * math.cos(ang) + l * math.sin(ang), b[1] - t * math.sin(ang) - l * math.cos(ang)),
                   (b[0] - t * math.cos(ang) - l * math.sin(ang), b[1] - t * math.sin(ang) + l * math.cos(ang))], fill=cor)


def main():
    W, H = 3080, 1800
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    d.text((100, 60), "TM-Smart · Como a placa funciona", font=mont(64), fill=INK)
    d.text((100, 148), "Onde fica cada parte e o caminho do sinal, da entrada até as saídas.", font=lato(38), fill=SOFT)
    d.rectangle([100, 214, 280, 222], fill=VERM)

    # foto com marcadores
    foto = Image.open(FOTO).convert("RGB")
    k = 1040 / foto.width
    foto = foto.resize((1040, round(foto.height * k)), Image.LANCZOS)
    fx, fy = 100, 270
    im.paste(foto, (fx, fy))
    for n, (x, y) in MARCAS.items():
        X, Y = fx + x * k, fy + y * k
        d.ellipse([X - 34, Y - 34, X + 34, Y + 34], fill=VERM, outline="white", width=6)
        d.text((X, Y), str(n), font=mont(36), fill="white", anchor="mm")

    # blocos à direita
    x0 = 1210
    b_pow = caixa(d, x0, 290, 500, *BLOCOS["power"])
    b_in = caixa(d, x0, 640, 500, *BLOCOS["in"])
    b_mcu = caixa(d, x0 + 580, 430, 580, *BLOCOS["mcu"], destaque=True)
    b_mem = caixa(d, x0 + 580, 1150, 580, *BLOCOS["mem"])
    xs = x0 + 1300
    b_disp = caixa(d, xs, 270, 470, *BLOCOS["disp"])
    b_out = caixa(d, xs, 450, 470, *BLOCOS["out"])
    b_alm = caixa(d, xs, 760, 470, *BLOCOS["alm"])
    b_485 = caixa(d, xs, 1030, 470, *BLOCOS["485"])
    b_ble = caixa(d, xs, 1300, 470, *BLOCOS["ble"])

    meio = lambda b: ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    # entrada -> A/D -> micro
    seta(d, (b_in[2] + 6, meio(b_in)[1]), (b_mcu[0] - 8, meio(b_in)[1]))
    # fonte alimenta tudo (tracejado)
    x_f = meio(b_pow)[0]
    for y in range(b_pow[3] + 10, b_in[1] - 10, 26):
        d.line([(x_f, y), (x_f, y + 13)], fill=VERM, width=6)
    d.text((x_f + 20, (b_pow[3] + b_in[1]) / 2), "alimenta", font=lato(28, True), fill=VERM, anchor="lm")
    # micro <-> memória
    seta(d, (meio(b_mcu)[0], b_mcu[3] + 6), (meio(b_mcu)[0], b_mem[1] - 8), dupla=True)
    # micro -> saídas
    # barramento: do micro sai uma linha vertical que distribui para cada saída
    xb = b_mcu[2] + 70
    ym = meio(b_mcu)[1]
    d.line([(b_mcu[2], ym), (xb, ym)], fill=AZUL, width=8)
    d.line([(xb, meio(b_disp)[1]), (xb, meio(b_ble)[1])], fill=AZUL, width=8)
    for b, dupla in ((b_disp, False), (b_out, False), (b_alm, False), (b_485, True), (b_ble, True)):
        y = meio(b)[1]
        seta(d, (xb, y), (b[0] - 8, y))
        if dupla:
            seta(d, (b[0] - 8, y), (xb + 34, y))

    # rodapé
    d.text((1210, 1560), "Setas duplas: comunicação nos dois sentidos (leitura e configuração).", font=lato(32), fill=SOFT)
    d.text((1210, 1606), "Os números na foto mostram onde fica cada bloco na placa.", font=lato(32), fill=SOFT)
    aviso = "VALIDAR: posições identificadas pela foto (códigos dos chips ilegíveis); memória marcada como provável."
    d.rounded_rectangle([1200, 1660, W - 100, 1730], radius=10, fill="#fff3c4")
    d.text((1220, 1695), aviso, font=lato(30), fill="#7a5200", anchor="lm")

    im.save(SAIDA, optimize=True)
    print("ok", SAIDA)


if __name__ == "__main__":
    main()
