#!/usr/bin/env python3
"""Gera o manual online do medidor de vazão tipo vórtex TMVZ (uma página por modelo) e os QR codes.

Uso:
    python3 manuais-online/vortex/build.py            # página + PDF + QR codes
    python3 manuais-online/vortex/build.py --sem-pdf  # mais rápido, sem PDF
    python3 manuais-online/vortex/build.py --sem-qr   # não gera QR codes

Saída:
    site/<modelo>/index.html (+ manual-<modelo>.pdf)  -> publicado no Cloudflare Pages
    manuais-online/vortex/qrcodes/                     -> QR codes e etiquetas para imprimir

Usa o mesmo estilo, ícones e gerador de etiquetas do manual eletromagnético (../eletromagnetico/build.py).

Fontes técnicas: "Manual Medidor de Vazão Vortex TMVZ - 2023" (Techmeter) e as fotos da unidade
TMVZ-R-1-5-500-Z-300 recebida em 2025 (midia/fotos-produtos/2026-12-vortex-remoto/). Texto reescrito para o
cliente. Dado sem confirmação leva a marca VALIDAR.
"""
import html, importlib.util, json, shutil, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SITE = RAIZ / "site"
CFG = json.loads((AQUI / "modelos.json").read_text(encoding="utf-8"))

_spec = importlib.util.spec_from_file_location("em", AQUI.parent / "eletromagnetico" / "build.py")
em = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(em)
tabela, CONTATO, ZAP = em.tabela, em.CONTATO, em.ZAP


def V(txt):
    return f'<span class="validar">VALIDAR: {txt}</span>'


def fig(img, legenda, largura=None, classe=""):
    w = f' style="width:{largura}"' if largura else ""
    return (f'<figure class="fig {classe}"><a href="../a/img/{img}" target="_blank" title="Abrir a imagem ampliada">'
            f'<img src="../a/img/{img}" alt="{html.escape(legenda)}" loading="lazy"{w}></a><figcaption>{legenda}</figcaption></figure>')


def tecla(t):
    return f'<span class="tecla">{t}</span>'


M, S, Z = tecla("M"), tecla("S"), tecla("Z")


# ---------------------------------------------------------------- capítulos
def cap_conheca():
    return f"""
<p>O medidor vórtex mede a <b>vazão de líquidos, gases e vapor</b>. Dentro do tubo há um prisma (corpo de geração) que gera
vórtices alternados dos dois lados, um atrás do outro. Quanto maior a velocidade do fluido, mais vórtices por segundo.
Um sensor piezoelétrico, que <b>não toca o fluido</b>, conta esses redemoinhos e o conversor transforma a contagem em vazão.</p>
<ul>
  <li><b>Sem partes móveis:</b> não tem rotor nem engrenagem para desgastar.</li>
  <li><b>Um só medidor para líquido, gás e vapor</b>, inclusive vapor saturado e superaquecido.</li>
  <li><b>Compensação de pressão e temperatura</b> para medir gás e vapor em massa ou em volume corrigido.</li>
  <li><b>Saídas:</b> 4-20 mA, pulsos e RS485 / Modbus. HART opcional.</li>
</ul>
<h3>Versão remota</h3>
<p>No TMVZ remoto o <b>sensor</b> fica na tubulação e o <b>conversor com display</b> fica separado, preso num suporte e ligado ao sensor por cabo.
É indicado quando o ponto de medição é quente, alto ou de difícil acesso.</p>
<div class="figs">{fig("tmvz-sensor.png", "Sensor: caixa de ligação na haste, com o transdutor de pressão e o cabo para o conversor.")}{fig("tmvz-conversor.png", "Conversor remoto com display e teclas M, S e Z, no suporte.")}</div>
<ul>
  <li><b>Sensor:</b> corpo flangeado em aço inox, haste e caixa de ligação, com <b>transdutor de pressão</b> incorporado ao corpo para a compensação.</li>
  <li><b>Conversor remoto:</b> display de cristal líquido e três teclas ({M} {S} {Z}), com suporte para parede ou tubo.</li>
  <li><b>Cabo</b> de ligação entre sensor e conversor. Comprimento padrão: <b>10 metros</b>.</li>
</ul>"""


def cap_recebimento():
    return f"""
<ul>
  <li>Ao receber, confira se vieram <b>sensor, conversor, suporte e cabo</b> e a integridade dos componentes.</li>
  <li>Transporte o medidor na embalagem e <b>evite quedas e batidas</b>: o sensor é sensível e pode perder precisão.</li>
  <li>Não carregue o sensor pela haste nem pelo transdutor de pressão.</li>
</ul>
<h3>Plaqueta</h3>
<p>A plaqueta fica na caixa do conversor. Guarde estes dados: são eles que o suporte vai pedir.</p>
{fig("tmvz-placa.jpg", "Exemplo de plaqueta do TMVZ remoto.")}
{tabela(["Campo", "O que é", "No exemplo"], [
    ["Model", "Código do modelo", "TMVZ-R-1-5-500-Z-300-Remote Type"],
    ["Measuring Range", "Faixa de vazão ajustada", "30-300 m³/h"],
    ["Factor", "Fator K: pulsos por m³ desta unidade, obtido na calibração", "10035 1/m³"],
    ["Nominal Diameter", "Diâmetro nominal (DN)", "50 mm"],
    ["Nominal Pressure", "Classe de pressão dos flanges", "300# (ANSI 300)"],
    ["Accuracy", "Precisão", "1,0%"],
    ["Date / Serial No.", "Data de fabricação e número de série", "Nov/2025 · 25112324"]], ["cod", None, None])}
<div class="nota">O <b>fator K da plaqueta</b> é o da calibração desta unidade e vale mais que o valor de tabela. Não troque esse valor no conversor.</div>"""


def cap_instalacao():
    retos = tabela(["O que há antes do medidor", "Trecho reto antes", "Trecho reto depois"], [
        ["Expansão concêntrica, válvula aberta", "25 DN", "5 DN"],
        ["Redução concêntrica, válvula aberta", "25 DN", "5 DN"],
        ["Uma curva de 90°", "25 DN", "5 DN"],
        ["Duas curvas em S (mesmo plano)", "25 DN", "5 DN"],
        ["Duas curvas em L (planos diferentes)", "40 DN", "5 DN"],
        ["Válvula de controle parcialmente aberta", "50 DN", "5 DN"]], [None, "c", "c"])
    return f"""
<div class="aviso"><b>Antes de instalar:</b> confira se o fluido, a faixa de vazão, o diâmetro e a classe dos flanges do medidor estão em consonância com a aplicação.</div>
<h3>Posição</h3>
<ul>
  <li>Pode ser instalado na <b>horizontal</b> ou na <b>vertical</b>. Na vertical com líquido, o fluxo deve ser <b>de baixo para cima</b>, para o tubo ficar sempre cheio.</li>
  <li>Em vapor ou fluido quente sem isolamento térmico suficiente, instale na vertical com fluxo <b>de cima para baixo</b>.</li>
  <li>Respeite a <b>seta de sentido do fluxo</b> gravada no corpo.</li>
</ul>
<h3>Trechos retos</h3>
<p>O vórtex precisa de fluxo bem formado. Deixe tubo reto, sem válvulas, curvas ou derivações, antes e depois do medidor.
DN é o diâmetro do tubo.</p>
{retos}
<ul>
  <li>Válvula de controle vai <b>depois</b> do medidor, nunca antes.</li>
  <li>Se não houver espaço para o trecho reto antes, a alternativa é instalar um retificador de fluxo. Fale com o suporte.</li>
</ul>
<h3>Vibração</h3>
<p>Vibração na tubulação gera leitura falsa. Instale longe de bombas e compressores. Se a linha vibrar, coloque um suporte fixo
na tubulação a uma distância de <b>2 DN antes</b> do medidor.</p>
<h3>Tomadas de pressão e temperatura</h3>
<p>Quando a compensação usar tomadas na tubulação (e não o transdutor montado no corpo), faça-as <b>depois</b> do medidor:
pressão entre <b>3 e 5 DN</b> e temperatura entre <b>5 e 8 DN</b>.</p>
<h3>Montagem</h3>
<ul>
  <li>Alinhe o medidor no centro da tubulação, com as juntas sem invadir a passagem do fluido.</li>
  <li>Limpe rebarbas e restos de solda da linha antes de montar.</li>
  <li>Aterre o corpo do medidor e a blindagem dos cabos.</li>
  <li>Depois das ligações, <b>aperte bem as tampas</b> do sensor e do conversor para manter a vedação contra água e umidade.</li>
  <li>Fixe o conversor remoto no suporte, em local protegido de sol e chuva diretos e de fácil leitura.</li>
</ul>"""


def cap_ligacoes():
    bornes = tabela(["Borne", "Ligação"], [
        ["+ / −", "Alimentação 12 a 24 Vcc"],
        ["⎍", "Saída de pulsos"],
        ["A / B", "RS485 / Modbus"],
        ["I<sub>0</sub>", "Saída 4-20 mA isolada"],
        ["I+ / I−", "Transdutor de pressão: alimentação (excitação + e −)"],
        ["A+ / A−", "Transdutor de pressão: sinal (+ e −)"]], ["cod", None])
    cor = lambda nome, hexa: (f'<span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:{hexa};'
                              f'border:1px solid #8a94a6;vertical-align:-2px;margin-right:6px"></span>{nome}')
    cabo = tabela(["Fio", "No sensor", "No conversor", "Função"], [
        [cor("Branco", "#ffffff"), "XT1", "Bloco do sensor", "Sinal do sensor de vórtices"],
        [cor("Preto", "#111111"), "XT2", "Bloco do sensor", "Sinal do sensor de vórtices"],
        [cor("Marrom", "#8b4a12"), "PT1", "Bloco Pt", "Sensor de temperatura (PT1000)"],
        [cor("Roxo", "#9b4dff"), "PT2", "Bloco Pt", "Sensor de temperatura (PT1000)"],
        [cor("Vermelho", "#ff1a1a"), "I+", "Borne 1 (I+)", "Transdutor de pressão: alimentação +"],
        [cor("Cinza", "#8c8c8c"), "I−", "Borne 2 (I−)", "Transdutor de pressão: alimentação −"],
        [cor("Laranja", "#ff8a00"), "A+", "Borne 3 (A+)", "Transdutor de pressão: sinal +"],
        [cor("Azul", "#1f6fd9"), "A−", "Borne 4 (A−)", "Transdutor de pressão: sinal −"]])
    return f"""
<div class="aviso"><b>Atenção:</b> faça as ligações com a alimentação <b>desligada</b>.</div>
{fig("tmvz-ligacoes-v3.png", "Ligações do conversor remoto: alimentação, pulsos, RS485 / Modbus, 4-20 mA e transdutor de pressão.")}
{bornes}
<h3>Cabo entre sensor e conversor</h3>
<p>O cabo tem 8 fios coloridos. Cada cor sai de um borne da caixa de ligação do sensor e entra no borne correspondente do conversor.</p>
{fig("tmvz-cabo-cores.png", "Cores do cabo: à esquerda, a caixa de ligação do sensor; à direita, o conversor remoto.")}
{cabo}
<h3>Transdutor de pressão</h3>
<p>O transdutor de pressão é ligado nos bornes <b>I+ / I−</b> (alimentação) e <b>A+ / A−</b> (sinal).
Na unidade das fotos o transdutor é de <b>0 a 4 MPa</b>. A resistência do circuito do sensor deve ficar entre 3 e 6 kΩ.</p>
<h3>Sensor de temperatura (opcional)</h3>
<p>Para compensação automática de temperatura, o medidor usa um <b>PT1000 a 2 fios</b>. No cabo, ele vem pelos fios <b>marrom e roxo</b> (PT1 e PT2 no sensor), ligados no bloco <b>Pt</b> do conversor.</p>
<h3>Saídas</h3>
<ul>
  <li><b>4-20 mA a 2 fios</b>, isolada. Carga máxima de 500 Ω.</li>
  <li><b>Pulsos:</b> de 2 a 3.000 Hz. Nível baixo até 1 V e nível alto a partir de 6 V.</li>
  <li><b>RS485 / Modbus:</b> use cabo par trançado blindado.</li>
  <li>Aterre o corpo do medidor e a blindagem dos cabos.</li>
</ul>"""


def cap_display():
    return f"""
{fig("tmvz-visor-zoom.png", "Display e teclas do conversor remoto: M, S e Z, da esquerda para a direita.", classe="foto-prod")}
<p>A <b>linha de cima</b> (6 dígitos) mostra a vazão instantânea. A <b>linha de baixo</b> (8 dígitos) mostra o totalizador.
Toque rápido em {M} para trocar o que aparece embaixo: frequência, pressão, temperatura, densidade, corrente de saída ou porcentagem da faixa.
Um ícone ao lado indica qual grandeza está na tela.</p>
{tabela(["Tecla", "O que faz"], [
    [M, "<b>Toque rápido:</b> sobe uma página ou soma 1 ao dígito.<br><b>Segurando 3 s:</b> entra no parâmetro e salva"],
    [S, "Desce uma página ou passa para o próximo dígito e para a vírgula"],
    [Z, "Entra e sai do modo de configuração. Dentro de um parâmetro, sai sem salvar"]], ["cod", None])}
<p>O display tem luz de fundo e guarda os dados se faltar energia.</p>"""


def cap_configuracao():
    return f"""
<div class="nota">O medidor sai da Techmeter <b>configurado e calibrado</b> com os dados do pedido: diâmetro, fluido, faixa, fator K e saídas.
Mexa só no que precisar.</div>
<h3>Como configurar</h3>
<ol>
  <li>Na tela de medição, aperte {Z}. O conversor entra no modo de configuração.</li>
  <li>O número do parâmetro aparece no <b>canto inferior esquerdo</b>. Use {M} e {S} para chegar ao número desejado.</li>
  <li>Segure {M} até o valor piscar.</li>
  <li><b>Lista de opções:</b> toque {M} ou {S} para trocar a opção.<br><b>Número:</b> toque {S} para escolher o dígito e {M} para mudar o valor.
      Depois do último dígito, {S} faz os pontos decimais piscarem: escolha a posição da vírgula com {M}.</li>
  <li>Segure {M} por 3 segundos para <b>salvar</b>. Para sair sem salvar, aperte {Z}.</li>
  <li>Aperte {Z} de novo para voltar à tela de medição.</li>
</ol>
<details><summary>Exemplo: mudar a vazão máxima de 200 para 400</summary><div>
<ol>
  <li>Aperte {Z} e vá até o parâmetro <b>06</b>.</li>
  <li>Segure {M} até o primeiro dígito piscar.</li>
  <li>Toque {S} para ir ao dígito do 2 e toque {M} até aparecer 4.</li>
  <li>Confira a vírgula, segure {M} por 3 segundos para salvar e aperte {Z} para sair.</li>
</ol></div></details>
<h3>Parâmetros do dia a dia</h3>
{tabela(["Nº", "Parâmetro", "Como ajustar"], [
    ["01", "Bloqueio do teclado", "Liga / desliga. Segure M para destravar"],
    ["02", "Alarme de vazão baixa", "Em % da faixa"],
    ["03", "Alarme de vazão alta", "Em % da faixa"],
    ["04", "Tipo de medição", "Liq_0 líquido em volume · Liq_1 líquido em massa · Gas_0 gás em volume · Gas_1 gás em massa · ST_0 vapor em volume · ST_1 vapor em massa · ST_2 vapor saturado com compensação de temperatura · ST_3 vapor saturado com compensação de pressão"],
    ["05", "Unidade da vazão", "Nm³/h, m³/h, m³/min, L/h, L/min, t/h, kg/h e outras. O totalizador usa a mesma unidade"],
    ["06", "Vazão máxima (fundo de escala, 20 mA)", "Valor numérico"],
    ["07", "Densidade do fluido", "Gases em kg/m³ · líquidos em g/cm³"],
    ["08", "Pressão de trabalho (gases)", "Em kPa"],
    ["09", "Temperatura de trabalho (gases)", "Em °C"],
    ["10", "Corte de vazão baixa", "0 a 20% da faixa. Abaixo disso o display mostra zero"],
    ["11", "Amortecimento", "0 a 64 segundos. Valor maior deixa a leitura mais estável e mais lenta"],
    ["14", "Zerar o totalizador", "Aparece ACC-y. Segure M para zerar"],
    ["15", "Estouros do totalizador", "Só leitura. Conta quantas vezes o total passou de 9.999.999"]], ["cod", None, None])}
<h3>Parâmetros protegidos</h3>
<p>Diâmetro, faixa de frequência, fator K, coeficiente de pulsos, calibração da saída 4-20 mA e calibração dos sensores de pressão e
temperatura ficam protegidos por <b>código de acesso</b>. Eles vêm ajustados de fábrica e uma alteração errada tira o medidor de calibração.
Se precisar mudar algum, ou restaurar a configuração de fábrica, <b>fale com o suporte</b>.</p>
<div class="aviso">Se trocar o <b>diâmetro</b> ou o <b>tipo de fluido</b>, as frequências, o ganho e o fator K também precisam ser refeitos. Faça isso só com o suporte.</div>"""


def cap_problemas():
    return f"""
<h3>Alarmes</h3>
<ul>
  <li><b>Vazão abaixo ou acima do alarme</b> (parâmetros 02 e 03): o display mostra o ícone de alarme correspondente.</li>
  <li><b>Falha no sinal do sensor de pressão</b> (com leitura automática de pressão): o display indica a falha.</li>
  <li>Em falha, a saída de corrente vai para <b>3,8 mA</b> (alarme baixo) ou <b>22 mA</b> (alarme alto), conforme a configuração.</li>
</ul>
<h3>O que verificar</h3>
{tabela(["Sintoma", "Verifique"], [
    ["Display apagado", "Alimentação nos bornes + e −, polaridade e tensão"],
    ["Vazão sempre zero", "Se a vazão está acima do mínimo da faixa e do corte de vazão baixa (parâmetro 10) e se o sentido do fluxo bate com a seta do corpo"],
    ["Leitura com o processo parado", "Vibração na tubulação e aterramento. Veja o capítulo de instalação"],
    ["Leitura instável ou fora do esperado", "Trechos retos antes e depois do medidor, válvula de controle antes do medidor, tubo parcialmente cheio (líquido)"],
    ["Valor de gás ou vapor diferente do esperado", "Tipo de medição (04), densidade, pressão e temperatura (07 a 09) ou a ligação do transdutor de pressão"],
    ["Configuração alterada por engano", "Não tente refazer os parâmetros protegidos. Fale com o suporte para restaurar a configuração de fábrica"]])}"""


def cap_especificacoes():
    gerais = tabela(["Item", "Especificação"], [
        ["Fluidos", "Líquidos, gases e vapor"],
        ["Diâmetros", "DN15 a DN600"],
        ["Conexão", "Flange ANSI 150#, ANSI 300# ou DIN PN16; wafer"],
        ["Material do corpo", f"Aço inox {V('o manual 2023 cita 1Cr18Ni9Ti e inox 304; confirmar o material')}"],
        ["Precisão", "±1,0% ou ±1,5% (conforme modelo)"],
        ["Rangeabilidade", "1:8 a 1:30"],
        ["Velocidade do fluido", "Líquidos 0,4 a 7 m/s · gases 4 a 60 m/s · vapor 5 a 70 m/s"],
        ["Temperatura do fluido", f"-40 a 200 °C ou -40 a 280 °C; versão até 350 °C {V('confirmar o limite inferior da versão 350 °C')}"],
        ["Pressão nominal", f"1,6 · 2,5 · 4,0 MPa; maiores sob consulta {V('o manual 2023 cita 64 MPa, provável 6,4 MPa')}"],
        ["Alimentação", f"{V('12 a 24 Vcc ou 12 a 32 Vcc')}; 3,6 V nas versões a bateria"],
        ["Saídas", "4-20 mA a 2 fios (carga até 500 Ω) · pulsos 2 a 3.000 Hz · RS485 / Modbus · HART opcional"],
        ["Compensação", "Pressão (transdutor) e temperatura (PT1000), manual ou automática"],
        ["Display", "LCD com luz de fundo, 2 linhas (6 + 8 dígitos), teclas M, S e Z"],
        ["Temperatura ambiente", "Remoto: -40 a 65 °C · integral: -20 a 55 °C"],
        ["Umidade relativa", "5 a 93%"],
        ["Vibração admissível", "Até 0,2 g"],
        ["Proteção", f"IP65 {V('o manual 2023 cita Ex ia IIC T6 Ga; confirmar se há certificado para atmosfera explosiva')}"]], ["cod", None])
    liq = [("15", "0,8 a 9"), ("20", "1,2 a 15"), ("25", "2 a 18"), ("32", "2,5 a 30"), ("40", "3 a 48"), ("50", "5 a 75"),
           ("65", "8 a 120"), ("80", "14 a 180"), ("100", "22 a 300"), ("125", "40 a 450"), ("150", "56 a 660"), ("200", "100 a 1.200"),
           ("250", "150 a 1.800"), ("300", "200 a 2.500"), ("350", "280 a 3.500"), ("400", "380 a 4.500"), ("450", "480 a 6.000"),
           ("500", "600 a 7.000"), ("600", "800 a 10.000")]
    gas = ["3 a 50", "5 a 80", "6 a 120", "10 a 150", "16 a 320", "25 a 500", "40 a 800", "60 a 1.240", "100 a 2.000", "150 a 3.000",
           "200 a 4.500", "300 a 8.000", "500 a 12.000", "800 a 18.000", "1.000 a 24.000", "1.500 a 30.000", "2.000 a 40.000",
           "2.500 a 50.000", "3.000 a 70.000"]
    faixas = tabela(["DN", "Líquido (água), m³/h", "Gás (ar em condição de referência), m³/h"],
                    [[f"DN{d}", l, g] for (d, l), g in zip(liq, gas)], ["cod", "c", "c"])
    a300 = tabela(["DN", "L", "Ø ext. flange", "Ø furação", "Espessura", "Ø furos", "Furos"], [
        ["25", "170", "123,9", "88,9", "17,5", "19,1", "4"], ["32", "170", "133,3", "98,6", "19,0", "19,1", "4"],
        ["40", "190", "155,4", "114,3", "20,6", "22,4", "4"], ["50", "190", "165,1", "127,0", "22,3", "19,1", "8"],
        ["65", "220", "190,5", "149,4", "25,4", "22,4", "8"], ["80", "220", "209,5", "168,1", "28,4", "22,4", "8"],
        ["100", "240", "254,0", "200,1", "34,7", "22,4", "8"], ["125", "260", "279,4", "234,9", "35,0", "22,4", "8"],
        ["150", "280", "317,5", "269,7", "36,5", "22,4", "12"], ["200", "300", "381,0", "330,2", "41,1", "25,4", "12"],
        ["250", "360", "444,5", "387,3", "47,7", "28,4", "16"], ["300", "400", "520,7", "450,8", "50,8", "31,7", "16"]],
        ["cod", "c", "c", "c", "c", "c", "c"])
    a150 = tabela(["DN", "L", "Ø ext. flange", "Ø furação", "Espessura", "Ø furos", "Furos"], [
        ["25", "170", "108,0", "79,5", "14,2", "15,0", "4"], ["32", "170", "117,3", "88,9", "15,7", "15,7", "4"],
        ["40", "190", "127,0", "98,6", "17,5", "15,7", "4"], ["50", "190", "152,4", "120,7", "19,1", "19,1", "4"],
        ["65", "220", "177,8", "139,7", "22,4", "19,1", "4"], ["80", "220", "190,5", "152,4", "23,9", "19,1", "4"],
        ["100", "240", "228,6", "190,5", "23,9", "19,1", "8"], ["125", "260", "254,0", "215,9", "23,9", "22,4", "8"],
        ["150", "280", "279,4", "241,3", "25,4", "22,4", "8"], ["200", "300", "342,9", "298,5", "28,4", "22,4", "8"],
        ["250", "360", "406,4", "362,0", "30,2", "25,4", "12"], ["300", "400", "482,6", "431,8", "31,75", "25,4", "12"]],
        ["cod", "c", "c", "c", "c", "c", "c"])
    pn16 = tabela(["DN", "L", "Ø ext. flange", "Ø furação", "Espessura", "Ø furos", "Furos"], [
        ["25", "170", "115", "85", "16", "14", "4"], ["32", "170", "140", "100", "16", "18", "4"], ["40", "190", "150", "110", "16", "18", "4"],
        ["50", "190", "165", "125", "18", "18", "4"], ["65", "220", "185", "145", "18", "18", "4"], ["80", "220", "200", "160", "20", "18", "8"],
        ["100", "240", "220", "180", "20", "18", "8"], ["125", "260", "250", "210", "22", "18", "8"], ["150", "280", "285", "240", "22", "22", "8"],
        ["200", "300", "340", "295", "24", "22", "12"], ["250", "360", "405", "355", "26", "26", "12"], ["300", "400", "460", "410", "28", "26", "12"]],
        ["cod", "c", "c", "c", "c", "c", "c"])
    return f"""
{gerais}
<h3>Faixas de vazão</h3>
<p>Faixas típicas por diâmetro. A faixa real depende do fluido, da densidade e da viscosidade nas condições de trabalho:
a do seu medidor está na plaqueta. Para gás em outra densidade e para vapor, a Techmeter faz o dimensionamento.</p>
{faixas}
<h3>Dimensões (mm)</h3>
<p>L é o comprimento face a face do medidor. A altura total do sensor remoto: {V("confirmar a altura H do sensor remoto por DN")}.</p>
<details open><summary>Flange ANSI 300#</summary><div>{a300}</div></details>
<details><summary>Flange ANSI 150#</summary><div>{a150}</div></details>
<details><summary>Flange DIN PN16</summary><div>{pn16}</div></details>
<p>Dimensões do conversor remoto e do suporte: {V("medir o conversor remoto e o suporte")}.</p>"""


def cap_suporte():
    c = CONTATO
    return f"""
<p>Dúvidas na instalação, na configuração ou no dimensionamento? Fale com a assistência técnica Techmeter.</p>
{tabela(["Canal", "Contato"], [
    ["WhatsApp", c["zap"]], ["Telefone", c["tel"]], ["Suporte técnico", c["suporte"]],
    ["Comercial", c["vendas"]], ["Atendimento", c["horario"]]])}
<p>Para agilizar, tenha em mãos o <b>modelo e o número de série</b> da plaqueta, o fluido medido e, se possível, fotos da instalação e do display.</p>
<p>A Techmeter também faz <b>calibração</b>, start-up e manutenção em todo o Brasil.</p>"""


# ---------------------------------------------------------------- página
def pagina(m, base_url):
    caps = [
        ("conheca", "Conheça o equipamento", cap_conheca()),
        ("recebimento", "Recebimento e plaqueta", cap_recebimento()),
        ("instalacao", "Instalação", cap_instalacao()),
        ("ligacoes", "Ligações elétricas", cap_ligacoes()),
        ("display", "Display e teclas", cap_display()),
        ("configuracao", "Configuração", cap_configuracao()),
        ("problemas", "Alarmes e solução de problemas", cap_problemas()),
        ("especificacoes", "Especificações", cap_especificacoes()),
        ("suporte", "Suporte técnico", cap_suporte()),
    ]
    indice = "".join(f'<a href="#{i}"><b>{n}</b>{t}</a>' for n, (i, t, _) in enumerate(caps, 1))
    secoes = "".join(f'<section class="cap" id="{i}"><h2><b>{n}</b>{t}</h2><div class="corpo">{c}</div></section>' for n, (i, t, c) in enumerate(caps, 1))
    msg = f"Olá! Preciso de suporte com o medidor vórtex {m['curto']}."
    url = f"{base_url}/{m['slug']}/"
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Manual {html.escape(m['curto'])} · Techmeter</title>
<meta name="description" content="Manual do medidor de vazão vórtex {html.escape(m['nome'])}: instalação, ligações e configuração.">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#14204a">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="../a/estilo.css">
<style>
.figs .fig img, .fig.foto-prod img {{ width: 100%; height: 300px; object-fit: contain; border-radius: 8px;
  background: radial-gradient(ellipse at 50% 40%, #ffffff 0%, #eef3f9 100%); }}
.fig.foto-prod {{ max-width: 380px; margin-left: auto; margin-right: auto; }}
</style>
</head><body>
<header class="topo"><img src="../a/img/logo-techmeter.png" alt="TechMeter"><div class="t">Manual do produto<small>{html.escape(m['curto'])}</small></div><button type="button" id="ir-indice">Índice</button></header>
<main class="pagina">
  <div class="capa">
    <div><div class="eyebrow">Medidor de vazão tipo vórtex</div><h1>{html.escape(m['nome'])}</h1><p>{html.escape(m['resumo'])}</p></div>
    <div class="foto"><img src="../a/img/{m['foto']}" alt="{html.escape(m['nome'])}"></div>
  </div>
  <nav class="acoes">
    <a class="zap" href="https://wa.me/{ZAP}?text={html.escape(msg).replace(' ', '%20')}" target="_blank" rel="noopener">{em.I_ZAP}Suporte no WhatsApp</a>
    <a href="tel:{CONTATO['tel_link']}">{em.I_TEL}{CONTATO['tel']}</a>
    <a href="manual-{m['slug']}.pdf" download>{em.I_PDF}Baixar PDF</a>
  </nav>
  <div class="busca"><label for="busca" class="so-tela" style="position:absolute;left:-9999px">Buscar no manual</label>{em.I_BUSCA}<input id="busca" type="search" placeholder="Buscar no manual (ex.: trecho reto, 4-20 mA, totalizador)" autocomplete="off"><p class="vazio" id="busca-vazio" hidden>Nada encontrado. Tente outra palavra ou fale com o suporte.</p></div>
  <nav class="indice" aria-label="Índice">{indice}</nav>
  {secoes}
  <footer class="rodape"><b>Techmeter</b> · K&amp;K do Brasil Ltda. · Rua Pedrália, 70 – Vila Gumercindo – São Paulo/SP<br>{CONTATO['site']} · {CONTATO['vendas']}<br><a href="../">Ver outros produtos</a></footer>
</main>
<script src="../a/app.js"></script>
</body></html>"""


def main():
    base_url = CFG["url_base"].rstrip("/")
    (SITE / "a" / "img").mkdir(parents=True, exist_ok=True)
    for f in (AQUI / "img").iterdir():
        shutil.copy(f, SITE / "a" / "img" / f.name)
    for m in CFG["modelos"]:
        p = SITE / m["slug"]
        if p.exists(): shutil.rmtree(p)
        p.mkdir()
        (p / "index.html").write_text(pagina(m, base_url), encoding="utf-8")
        if "--sem-pdf" not in sys.argv and Path(em.CHROME).exists():
            subprocess.run([em.CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                            "--allow-file-access-from-files", f"--print-to-pdf={p / ('manual-' + m['slug'] + '.pdf')}",
                            (p / "index.html").as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
        print("ok", m["slug"])
    sys.path.insert(0, str(AQUI.parent)); import indice; indice.gerar()
    if "--sem-qr" not in sys.argv:
        itens = [(m["slug"], f"{base_url}/{m['slug']}/", m["curto"].split(" ", 1), ("MANUAL DO", "PRODUTO")) for m in CFG["modelos"]]
        em.qrcodes(base_url, itens, AQUI / "qrcodes")


if __name__ == "__main__":
    main()
