# Manual online — medidor de vazão eletromagnético

Manual para o cliente abrir pelo **QR code colado no equipamento**. Uma página por modelo, pensada para celular:
instalação, ligações, display, configuração básica, alarmes, especificações e suporte. Cada página tem busca,
botão de WhatsApp do suporte e PDF para baixar.

| Modelo | Página publicada |
|---|---|
| TM-EL Flangeado · conversor integrado | `/tm-el-integrado/` |
| TM-EL Flangeado · conversor remoto | `/tm-el-remoto/` |
| TMTC Tri-Clamp (sanitário) | `/tmtc-sanitario/` |
| TMWF Wafer | `/tmwf-wafer/` |

## Como atualizar

1. Edite o conteúdo em `build.py` (capítulos) ou os modelos em `modelos.json`.
2. Rode: `python3 manuais-online/eletromagnetico/build.py` (precisa de `qrcode[pil]` e Chromium).
3. O resultado vai para `site/<modelo>/` (CSS, fontes e imagens em `site/a/`, lista de produtos em `site/index.html`) e os QR codes para `qrcodes/`.
   Enquanto o endereço novo não estiver confirmado, rode com `--sem-qr` para não gerar QR com endereço provisório.

Endereços antigos (`/manual/eletromagnetico/...`) redirecionam para os novos pelo `site/_redirects`.

## Modelo 3D

Modelos com `"modelo_3d": true` mostram o 3D logo abaixo dos botões, só para girar e ver (cores padrão).
É o mesmo configurador de `modelos-3d/medidor-eletromagnetico/`, aberto com `?visualizar`, que esconde o painel de cores.
Se mudar o configurador, rode `python3 modelos-3d/gerar_site.py` antes deste build.

## QR codes

- `qrcodes/<modelo>-etiqueta.png`: etiqueta 60 × 40 mm (300 dpi) pronta para imprimir.
- `qrcodes/<modelo>-qr.svg` / `.png`: só o QR, para usar em outras artes.
- `qrcodes/lista-manuais-*`: QR e etiqueta da página com a lista de todos os modelos (para catálogo, balcão, proposta).
- **O endereço do QR não pode mudar depois de impresso.** O QR aponta para `url_base` em `modelos.json` + `/<modelo>/`
  (endereço curto, um por produto, sem categoria no caminho). Endereço atual: `https://techmeter-produtos.pages.dev`
  (projeto Cloudflare Pages `techmeter-produtos`, branch `main`, pasta `site`). Se um dia mudar para domínio próprio, o endereço antigo
  precisa continuar redirecionando, porque os QR impressos apontam para ele.

## Desenhos

As figuras de instalação, trechos retos, aterramento, display e dimensões seguem o traço dos desenhos Techmeter
em `desenhos/fonte/` (enviados pelo Felippe). O que não veio pronto é montado com as peças desses desenhos por
`desenhos/gerar_desenhos.py`, que grava em `img/`:

```bash
python manuais-online/eletromagnetico/desenhos/gerar_desenhos.py   # depois rode o build.py
```

As teclas do display são desenhadas como no produto (Função, para baixo, para cima, Enter). No texto do manual
do conversor redondo os símbolos F, ▼, ▲ e ↵ viram esses mesmos desenhos.

## Fontes

Conteúdo resumido do "Manual Eletromagnético KF – 2022" (Techmeter). Bornes, display quadrado e dimensões do
conversor remoto e do tri-clamp ainda são figuras extraídas desse manual. Fotos do TM-EL integrado: unidade fotografada na Techmeter.
As senhas do conversor não são publicadas na página (o cliente pede ao suporte).
