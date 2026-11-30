# Relatório de execução — 30/11/2026

**Projeto:** Sabor da Casa (front-end)  
**Ferramentas:** unittest + Playwright 1.57.0, Chromium headless, Python 3.13, Linux  
**Comando:** `CHROMIUM_PATH=/usr/bin/chromium python -m unittest discover -s qa/tests -v`

## Resultado registrado
- **Executados:** 12
- **Aprovados:** 12
- **Falhas:** 0
- **Erros na execução válida:** 0

Os testes usaram o HTML, CSS e JavaScript originais do projeto, injetados na memória do navegador. Cada teste recebeu uma página isolada. Não foi verificada a implantação do GitHub Pages, nem o funcionamento de banco de dados ou APIs (que não existem nesse protótipo).

| Arquivo | Git blob SHA-1 da versão testada |
|---|---|
| `index.html` | `17d011e54c6f9e5c3d693dcdec1c696de4bcbe96` |
| `styles.css` | `b2b94d84b31f64a512896cf23f8c64ea96071431` |
| `app.js` | `8cffa05b9ab6b7e3e1a9f1d8fba030ed4f105826` |

## Achado adicional
A exploração de troca de mesa com rascunho pendente identificou um **risco de cadastrar o pedido em mesa diferente daquela em que o item começou a ser montado**. Detalhes em [QA-001](ACHADO_QA_001.md). Esse achado **não** está entre os 12 casos aprovados.

## Limitações
A suíte não mede cobertura total de código nem substitui testes exploratórios com usuários reais, acessibilidade aprofundada, validação em múltiplos navegadores ou testes de produção. Uma primeira tentativa de navegação direta foi bloqueada pela política do ambiente; a execução válida utilizou conteúdo local em memória.

## Validação independente no GitHub Actions

A suíte também executou em runner do GitHub Actions com **12 testes aprovados** em 30/11/2026 (Ubuntu 24.04, Python 3.13, Chromium). A execução ocorreu sem falhas de teste. [Consultar execução e logs](https://github.com/Luan-Sz/sabor-da-casa/actions/runs/46487684003).
