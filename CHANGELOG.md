# Changelog

Todas as mudanças relevantes deste repositório são registradas aqui.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [Não lançado]

### Adicionado (vórtex)
- `manuais-online/vortex/`: manual online do medidor vórtex TMVZ remoto (`/tmvz-remoto/`), reescrito do manual TMVZ 2023, com foto sem fundo, plaqueta, régua de bornes, faixas de vazão e dimensões ANSI/DIN, PDF e QR/etiqueta. Pendências marcadas como VALIDAR.
- `manuais-online/indice.py`: página inicial com a lista de todos os produtos, por linha.
- `midia/fotos-produtos/2026-12-vortex-remoto/`: fotos da unidade TMVZ-R-1-5-500-Z-300.

### Alterado
- `site/`: manuais online em endereço curto por produto (`/tm-el-integrado/` etc.), arquivos comuns em `site/a/`, configurador 3D em `/3d/` e lista de produtos na página inicial. `site/_redirects` leva os endereços antigos `/manual/eletromagnetico/...` para os novos.
- QR codes e etiquetas do TM-EL agora apontam para `https://techmeter-produtos.pages.dev/<modelo>/`.

### Adicionado
- `cerebro/`: pacote para o projeto "Cérebro Techmeter" no Claude, com instruções, guia de marca, produtos e passo a passo.
- `midia/fotos-produtos/2026-11-tm-smart/tm-smart-nova-*`: imagem do TM-Smart com a membrana nova, sem fundo (original e quadrado 1000 px para sistemas).
- `documentos/manuais/tm-smart/tm-smart-radar-ligacao-A4.pdf`: folha de ligação TM-Smart + radar (feita no Figma) ajustada para A4, sem mudar o conteúdo, e versão `-impressao` com margem de 6 mm para impressora sem borda infinita.
- `midia/diagramas/fontes-de-tensao-1920x1080.png`: símbolos de fonte de tensão e bateria redesenhados em 1920×1080.
- `documentos/manuais/tm-smart/imagens/diagrama-placa.png`: como a placa do TM-Smart funciona (foto com as partes numeradas e caminho do sinal em blocos), gerado por `diagrama_placa.py`.
- `documentos/manuais/tm-smart/imagens/diagrama-ligacao.png`: diagrama de ligação do TM-Smart com a régua na ordem física da placa (gerado por `diagrama_ligacao.py`).
- Estrutura inicial do repositório: README, CLAUDE.md, CONTRIBUTING, CHANGELOG, `docs/` e template de PR.
- `docs/empresa.md` com informações públicas da Techmeter (produtos, serviços, mercados, contato).
- Projeto GEO (`projetos/geo/`): plano de 90 dias, checklist da semana 1, base com 50 prompts, planilha de registro, checklist de auditoria técnica e modelo da página do piloto de eletromagnético.
- Scripts `auditoria_geo.py` (robots, crawlers de IA, sitemap e estrutura das páginas) e `citation_share.py` (cálculo do AI Citation Share).
- GEO Ciclo 1 (`projetos/geo/ciclo1-eletromagnetico/`): documento da Mariana em Markdown, planilha `teste-prompts-ciclo1.xlsx` (teste D0, resumo automático e priorização para o Victor).
- `midia/fotos-produtos/`: 3 fotos do medidor com mostrador, recortadas (PNG sem fundo e JPG fundo branco).
- `midia/fotos-produtos/2026-11-03-conversor-compacto-ip67/`: imagem do conversor compacto com as cotas do desenho técnico (Ø104, 205, Ø80, Ø64, 8 furos Ø5 mm; medidas corrigidas em 05/11).
- `midia/simulacoes-internas/`: simulação interna da membrana LATM numa caixa de painel (não publicar).
- `modelos/manual-tecnico/`: modelo de manual técnico Techmeter (capa, índice automático, rodapé, contracapa) e gerador de PDF.
- `documentos/manuais/tm-smart/`: manual do TM-Smart (rascunho, com pendências marcadas como VALIDAR). Capa refeita para ficar fiel ao manual LATM 2025. Membrana oficial TM-Smart aplicada na imagem do produto e nova figura do painel frontal.
- `midia/fotos-produtos/2026-11-tm-smart/`: arte da membrana TM-Smart e montagens do produto.
- `modelos-3d/medidor-eletromagnetico/`: configurador 3D do medidor eletromagnético TM-EL, com troca de cor do cabeçote, das tampas e da base.
- `site/`: versão pública do configurador 3D para o Cloudflare Pages, gerada por `modelos-3d/gerar_site.py`.
- `documentos/catalogos/valvula-solenoide-g80/`: catálogo da válvula solenoide G80 no modelo Techmeter, em português, com especificações, materiais, gráficos de perda de carga redesenhados, dimensões com peso, códigos de pedido e bobina.
- `documentos/manuais/radar-80g/`: manual do radar 80G refeito em português no modelo Techmeter, com o protocolo RS485 Modbus incorporado.
- `documentos/manuais/radar-tmrc/`: manual do radar TMRC com a seção 7.5 Comunicação RS485 Modbus inserida no padrão visual do próprio manual.
- `campanhas/2026-11-linha-medicao/`: post do feed e stories da campanha da linha de medição (eletromagnético, ultrassônico, Woltmann WPH/WPI e hidrômetros).
- `midia/fotos-produtos/2026-11-24-tm-el-versoes/`: fotos oficiais das 3 versões do TM-EL (flangeado aço carbono, flangeado inox com PTFE e sanitário tri-clamp).
- `midia/fotos-produtos/2026-11-24-tm-el-estudio/`: 4 fotos do TM-EL integrado (frente, traseira, flange e plaqueta) sem fundo e com fundo de estúdio, cor e nitidez tratadas.
- `manuais-online/eletromagnetico/`: manual online do medidor eletromagnético (4 modelos), com busca, WhatsApp do suporte, PDF e QR codes/etiquetas por modelo e para a lista de manuais.

### Alterado
- Manual online, revisão do Felippe: aço carbono com variados revestimentos internos, sanitário com conexão tri-clamp ou SMS, "mantenha" na embalagem original, "não carregue" pelo conversor e "só se necessário" na configuração.
- Manual online: capítulo "Conheça o equipamento" ganhou a seção Versões (o medidor é fabricado em diversas versões; três delas com foto). Fotos oficiais no topo do TM-EL Integrado e do TMTC Tri-Clamp; a galeria antiga saiu.
- Manual online do TM-EL Integrado: foto da capa e galeria trocadas pelas versões sem fundo, com fundo de estúdio (traseira, flange e plaqueta). Saíram as fotos com caixas e pessoas ao fundo.
- Manual online do eletromagnético com figuras novas no traço dos desenhos Techmeter: 7 trechos retos (um para cada linha da tabela, que passou a usar DN), posição na tubulação, aterramento, display com as teclas reais do produto e dimensões do flangeado. Figura antiga de "posições corretas e incorretas" retirada. Figuras abrem ampliadas ao tocar.
- Manual online do eletromagnético, com as correções do Felippe: medidor depois da bomba, nova tabela de trechos retos (10 D a 50 D antes), saídas do conversor redondo marcadas como ativas, IVIN só no modelo remoto e fonte externa retirada da saída de pulso.
- Manual online do TM-EL Integrado: modelo 3D embutido na página, só para girar e ver (sem troca de cor). O configurador ganhou o modo `?visualizar` para isso; o configurador completo continua em `site/index.html`.
- `EM-01` a `EM-20` em `baseline/prompts.csv` substituídos pelos 20 prompts oficiais do Ciclo 1. Intenções alinhadas ao documento (informacional, seleção, comparação, aplicação, comercial, troubleshooting).
- `citation_share.py` ignora linhas ainda não preenchidas.
