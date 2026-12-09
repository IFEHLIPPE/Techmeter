# Cérebro Techmeter: como montar o projeto

Pacote para criar um **projeto no Claude** (claude.ai → Projetos → Novo projeto) que já conhece a Techmeter,
as regras e o padrão visual. Toda conversa aberta dentro do projeto começa sabendo disso.

## Passo a passo
1. Crie o projeto com o nome **Techmeter**.
2. Em **Instruções do projeto**, cole o conteúdo de [`INSTRUCOES.md`](INSTRUCOES.md).
3. Em **Conhecimento do projeto**, envie estes arquivos:

| Arquivo | Para quê |
|---|---|
| `docs/empresa.md` | Dados da empresa, contatos, equipe, mercados |
| `cerebro/marca.md` | Cores, fontes, logo, cabeçalho e rodapé |
| `cerebro/produtos.md` | Produtos, materiais prontos e pendências |
| `docs/decisoes.md` | Decisões já tomadas (para não refazer a discussão) |
| `docs/tarefas.md` | O que está em andamento |
| `modelos/manual-tecnico/assets/logo-techmeter.png` | Logo |
| PDFs finais (manual TM-Smart, catálogo G80, manual radar 80G) | Exemplos do padrão e fonte de dados técnicos |

## Projeto (conversa) x repositório (Claude Code)
- **Projeto no Claude:** conversar, escrever textos, responder cliente, revisar material, tirar dúvida técnica.
- **Repositório no Claude Code:** gerar e guardar arquivos (manuais, catálogos, site, QR codes, fotos).
  É a fonte oficial: o que muda lá deve ser atualizado no conhecimento do projeto.

## Manter atualizado
Quando mudar algo importante (contato, produto, decisão), atualize o arquivo aqui no repositório e
envie de novo ao projeto, substituindo a versão antiga.
