# Tarefas

Legenda: 🔲 a fazer · 🔄 em andamento · ✅ concluída

## Em andamento
- 🔄 **Manual online do medidor eletromagnético:** primeira versão pronta (`manuais-online/eletromagnetico/`). Falta: confirmar nomes e modelos vendidos, conversor do TMTC/TMWF, foto e dimensões do wafer, alimentação padrão, garantia, domínio definitivo do QR e publicar na `main`. Figuras refeitas no traço Techmeter em 23/11; falta confirmar a ordem das teclas e a altura H do integrado.
- 🔄 **GEO Ciclo 1 — Eletromagnético: scripts para vídeos** (e-mail da Mariana, 02/10/2026; detalhes em [`projetos/geo/ciclo1-eletromagnetico/`](../projetos/geo/ciclo1-eletromagnetico/README.md))
  - ✅ Trazer o documento para o repositório e montar a planilha de trabalho (`teste-prompts-ciclo1.xlsx`)
  - 🔄 Felippe + Mariana: testar os 20 prompts × 4 plataformas (aba "Teste D0"), iniciado em 15/10
  - 🔲 Victor: priorizar as perguntas para os vídeos (aba "Prioridade Victor")
  - 🔲 Felippe: volume dos termos no Planejador de Palavras-chave
  - 🔲 Felippe: exportar as consultas do Search Console (16 meses)
  - 🔲 Felippe: cadastrar no Bing Webmaster Tools e ativar o AI Performance
  - 🔲 Mariana: escolher o termo principal do hub
  - 🔲 Pedir à Mariana a definição da "estrutura de 22 blocos" do hub e as seções 1 e 9–11 do documento
- 🔄 **Projeto GEO: semana 1** (detalhes em [`projetos/geo/semana-1.md`](../projetos/geo/semana-1.md))
  - ✅ 20 prompts de Eletromagnético definidos pela Mariana (substituíram o rascunho)
  - 🔲 Revisar com a Mariana os outros 30 prompts (`projetos/geo/baseline/prompts.csv`)
  - 🔲 Rodar o baseline D0 nas plataformas e registrar em `registro.csv`
  - 🔲 Auditar robots.txt e sitemap (`ferramentas/auditoria_geo.py`)
  - 🔲 Levantar a situação do Search Console e do Bing Webmaster
  - 🔲 Mapear a página atual de Eletromagnético
  - 🔲 Apresentar o diagnóstico inicial para a Mariana
- 🔄 Completar `docs/empresa.md` (missão, clientes, contatos)

## A fazer
- 🔲 **Cérebro Techmeter:** criar o projeto no Claude com o pacote de `cerebro/` (Felippe)
- 🔄 **Catálogos online (QR):** endereço curto por produto já no site (`/<produto>/`). QR do TM-EL apontando para `techmeter-produtos.pages.dev`. Página do vórtex TMVZ remoto pronta (`/tmvz-remoto/`); falta resolver os VALIDAR listados em `manuais-online/vortex/README.md` antes de imprimir a etiqueta.
- 🔲 **Manual radar 80G:** resolver os VALIDAR (versão RS485, cores A/B, alimentação 18-28 x 14-28 V, app iOS, unidade dos registradores, sinal do deslocamento)
- 🔲 **Catálogo válvula G80:** passar dimensões, peso e código de pedido do tamanho 3", hoje "sob consulta" e as medidas A (3/4" e 1") e largura (1-1/2" e 2"), marcadas como VALIDAR
- 🔲 **Manual TM-Smart:** resolver as pendências marcadas como VALIDAR (corrente dos alarmes, logomarca e dados no firmware, nome do aplicativo). Definir a grafia do nome: a membrana diz "TM SMART" e o manual usa "TM-Smart". Trocar a montagem da capa por uma foto real quando houver unidade montada
- 🔲 Conseguir o logo Techmeter em vetor (.svg/.ai/.pdf) para trocar no modelo de manual
- 🔲 Projeto GEO: dias 16–45, construção do cluster de Eletromagnético

## Concluídas
- ✅ Campanha linha de medição: post do feed e stories em estilo comercial (`campanhas/2026-11-linha-medicao/`)
- ✅ Manual do radar 80G no modelo Techmeter, com protocolo Modbus
- ✅ Catálogo da válvula solenoide G80 refeito no modelo Techmeter, com os dados da ficha do fornecedor
- ✅ Configurador 3D do medidor eletromagnético TM-EL (`modelos-3d/`)
- ✅ Modelo de manual técnico Techmeter (`modelos/manual-tecnico/`) e primeiro manual: TM-Smart
- ✅ Estruturar o Projeto GEO no repositório: plano, rascunho dos 50 prompts, planilha de registro, checklist de auditoria, modelo da página e scripts
- ✅ Levantar informações públicas da empresa (site, LinkedIn, AECweb)
- ✅ Estruturar o repositório (README, docs, fluxo de Git)
