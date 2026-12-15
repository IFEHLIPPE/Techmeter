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

## Pendências

Nenhuma marca VALIDAR na página desde 2026-12-15: o Felippe revisou e fechou todos os pontos
(alimentação 12 a 24 Vcc, 4-20 mA isolada, cores do cabo, bloco Pt, material, temperatura, pressão, IP65).

Ficaram fora da página, para voltar quando houver dado:
- Tabela de codificação do modelo (TMVZ-R-1-5-500-Z-300).
- Altura H do sensor remoto por DN e dimensões do conversor remoto e do suporte.
- Certificação para atmosfera explosiva (o manual 2023 cita Ex ia IIC T6 Ga).
