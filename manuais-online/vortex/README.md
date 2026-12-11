# Manual online — medidor de vazão tipo vórtex (TMVZ)

Manual para o cliente abrir pelo **QR code colado no equipamento**, no mesmo padrão do eletromagnético
(celular, busca, WhatsApp do suporte e PDF).

| Modelo | Página publicada |
|---|---|
| TMVZ Vórtex · conversor remoto | `/tmvz-remoto/` |

## Como atualizar

1. Edite os capítulos em `build.py` ou os modelos em `modelos.json`.
2. Rode: `python3 manuais-online/vortex/build.py` (usa o estilo e o gerador de etiquetas de `../eletromagnetico/build.py`).
3. Saída: `site/tmvz-remoto/` (página e PDF), imagens em `site/a/img/`, QR codes em `qrcodes/`. A lista de produtos
   (`site/index.html`) é refeita por `../indice.py`.

## Fontes

- "Manual Medidor de Vazão Vortex TMVZ - 2023" (Techmeter), reescrito para o cliente. Códigos de acesso e de
  restauração de fábrica do manual **não vão para a página**: o cliente pede ao suporte.
- Fotos e plaqueta da unidade TMVZ-R-1-5-500-Z-300 em `midia/fotos-produtos/2026-12-vortex-remoto/`.
  `img/tmvz-remoto.png` é a foto IMG_3848 com o fundo removido.

## Pendências (VALIDAR na página)

- Alimentação: 12-24 Vcc ou 12-32 Vcc (o manual 2023 cita os dois; a caixa diz 24 Vcc).
- Ligação da saída 4-20 mA a 2 fios e ordem real da régua de bornes no conversor remoto.
- Cabo entre sensor e conversor: bornes e cores (comprimento padrão 10 m, confirmado pelo Felippe em 2026-12-09).
- Posição dos bornes T+ / T− (PT1000) no conversor remoto.
- Tabela de codificação do modelo (TMVZ-R-1-5-500-Z-300): retirada da página pelo Felippe em 2026-12-11; entra de volta quando houver a tabela.
- Material do corpo (1Cr18Ni9Ti x inox 304), limite inferior da versão 350 °C, pressão "64 MPa" (provável 6,4).
- Certificação Ex ia IIC T6 Ga.
- Altura H do sensor remoto e dimensões do conversor remoto e do suporte.
