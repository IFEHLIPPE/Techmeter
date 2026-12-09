#!/usr/bin/env python3
"""Gera site/index.html: a lista de todos os produtos com manual online.

Lê os modelos.json de cada linha (eletromagnetico/, vortex/ ...). É chamado pelo build.py de cada linha,
mas pode rodar sozinho:  python3 manuais-online/indice.py
"""
import html, json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
SITE = AQUI.parent / "site"

# ordem e título de cada linha na página inicial
LINHAS = [("eletromagnetico", "Medidores de vazão eletromagnéticos"),
          ("vortex", "Medidores de vazão tipo vórtex")]


def gerar():
    blocos = []
    for pasta, titulo in LINHAS:
        arq = AQUI / pasta / "modelos.json"
        if not arq.exists():
            continue
        modelos = json.loads(arq.read_text(encoding="utf-8"))["modelos"]
        cards = "".join(
            f'<a class="modelo" href="{m["slug"]}/">'
            + (f'<img src="a/img/{m["foto"]}" alt="">' if m.get("foto") else "<div></div>")
            + f'<div><b>{html.escape(m["curto"])}</b>{html.escape(m["resumo"])}</div></a>' for m in modelos)
        blocos.append(f'<h2 style="font:800 17px Montserrat;color:var(--ink);margin:22px 0 8px">{titulo}</h2>'
                      f'<div class="modelos">{cards}</div>')
    pagina = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Manuais dos produtos · Techmeter</title><meta name="theme-color" content="#14204a">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="a/estilo.css">
<style>@font-face{{font-family:Lato;src:url(a/fontes/Lato-Regular.ttf)}}@font-face{{font-family:Lato;font-weight:700;src:url(a/fontes/Lato-Bold.ttf)}}@font-face{{font-family:Montserrat;font-weight:100 900;src:url("a/fontes/Montserrat[wght].ttf")}}</style>
</head><body>
<header class="topo"><img src="a/img/logo-techmeter.png" alt="TechMeter"><div class="t">Manuais dos produtos<small>Techmeter</small></div></header>
<main class="pagina">
  <h1 style="font:800 24px Montserrat;color:var(--ink);margin:6px 0 4px">Escolha o seu produto</h1>
  <p style="color:var(--soft)">O modelo está na plaqueta do equipamento e na etiqueta do QR code.</p>
  {"".join(blocos)}
  <footer class="rodape"><b>Techmeter</b> · K&amp;K do Brasil Ltda. · www.techmeter.com.br · WhatsApp (11) 97643-5939</footer>
</main></body></html>"""
    (SITE / "index.html").write_text(pagina, encoding="utf-8")
    print("Gerado:", SITE / "index.html")


if __name__ == "__main__":
    gerar()
