# Registro de decisões

| Data | Decisão | Motivo |
|------|---------|--------|
| 2026-09-25 | Usar Conventional Commits em pt-BR e fluxo de branches + PR para a `main` | Histórico organizado e fácil de revisar |
| 2026-09-25 | Documentação centralizada em `docs/` | Um único lugar para informações da empresa, tarefas e decisões |
| 2026-09-25 | Projeto GEO de 90 dias com piloto em Medição de Vazão Eletromagnética | Definido pela gestão (Mariana) no plano do Notion |
| 2026-09-25 | Baseline GEO em CSV versionado no Git (`projetos/geo/baseline/`) | Histórico D0/D30/D60/D90 comparável e cálculo automático do AI Citation Share |
| 2026-10-06 | Ciclo 1 usa os 20 prompts da Mariana e 4 plataformas (ChatGPT, Google AI, Gemini, Copilot) | Definido no documento "GEO Ciclo1-Eletromagnetico - Scripts p videos" |
| 2026-10-06 | Planilha de teste em .xlsx (não CSV) | CSV com vírgula abre numa coluna só no Excel em português |
| 2026-11-04 | Manuais e catálogos gerados pelo modelo `modelos/manual-tecnico/` (HTML → PDF), no visual do manual LATM 2025 | Padronizar e agilizar os próximos materiais |
| 2026-11-04 | Manuais de produtos de fornecedor (white label) são reescritos com texto próprio, usando só os dados técnicos | Evitar cópia de material de terceiros e manter a voz da Techmeter |
| 2026-11-11 | Cloudflare Pages publica só a pasta `site/` | O repositório tem documentos internos que não devem ir para a internet |
| 2026-11-19 | Peças de redes sociais em estilo comercial, com fotos reais dos produtos | A versão com renderização 3D e ícones foi considerada "com cara de IA" |
| 2026-11-19 | Manual online com um QR code por modelo; senhas do conversor não ficam públicas | Cliente acessa só o manual do seu modelo; senha é passada pelo suporte |
| 2026-11-19 | A `main` é atualizada junto com a branch de trabalho sempre que o site (`site/`) muda | O Cloudflare Pages publica a `main`; autorizado pelo Felippe |
| 2026-11-19 | No manual online, o 3D aparece só para visualizar (cores padrão, sem painel) | Cliente precisa ver o equipamento; troca de cor é ferramenta de venda |
| 2026-12-09 | Manuais e catálogos online em endereço curto por produto (`/<produto>/`), sem categoria no caminho; uma página por produto | QR menor e link que não quebra se a linha mudar; endereços antigos redirecionam |
| 2026-12-09 | QR codes novos no projeto Cloudflare Pages `techmeter-produtos` (https://techmeter-produtos.pages.dev), não no `tm-el-3d` | Decisão do Felippe; domínio próprio fica para depois, com redirecionamento |
