# Testes e qualidade — Sabor da Casa

Esta pasta documenta um exercício prático de QA realizado no protótipo acadêmico. O foco é planejar testes, executar cenários verificáveis e registrar um achado de usabilidade.

## Evidências

- [Plano de testes](PLANO_DE_TESTES.md)
- [Casos de teste](CASOS_DE_TESTE.md)
- [Relatório da execução de 30/11/2026](RELATORIO_EXECUCAO_2026-11-30.md)
- [Achado QA-001: rascunho ao trocar de mesa](ACHADO_QA_001.md)
- [Suíte automatizada em Python/Playwright](tests/test_sabor_da_casa.py)

Foram **12 testes automatizados executados e aprovados** em Chromium headless. A automação cobre consulta de mesas, pedidos, validações, comportamento dos dados temporários, proteção contra interpretação de HTML e apresentação em celular. Um achado exploratório foi registrado separadamente; não foi contado como teste aprovado.

## Reproduzir

Requisitos: Python 3.10+ e Chromium disponível para Playwright.

```bash
pip install playwright==1.57.0
python -m playwright install chromium
python -m unittest discover -s qa/tests -v
```

No Linux com Chromium instalado, é possível indicar o executável por `CHROMIUM_PATH=/usr/bin/chromium`.

A suíte carrega o HTML/CSS/JavaScript local na memória do navegador. Não depende de hospedagem ou banco de dados e **não equivale a um teste do GitHub Pages publicado**. O projeto é apenas front-end, com dados ilustrativos.

Referência de metodologia: [ISTQB Certified Tester Foundation Level](https://istqb.org/) (classes de equivalência, limites e registro de defeitos).
