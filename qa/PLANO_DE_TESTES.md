# Plano de testes — Sabor da Casa

**Data:** 30/11/2026 | **Versão:** 1.0

## Objetivo
Verificar os principais fluxos de consulta de mesas e cadastro de pedidos do protótipo, identificando riscos e evidências reproduzíveis.

## Escopo
Incluído: situação das mesas, histórico, seleção, inclusão e remoção de itens, observações, validação de quantidade e nome, cadastro, atualização da interface, dados temporários e layout mobile.

Fora do escopo: banco de dados, APIs, login, permissões, pagamento, concorrência entre usuários e testes em múltiplos navegadores. O protótipo não implementa esses recursos.

## Riscos priorizados
1. Associar pedido à mesa errada.
2. Aceitar item inválido ou quantidade fora dos limites.
3. Não atualizar o estado da mesa depois do cadastro.
4. Interpretar texto fornecido como HTML executável.
5. Conteúdo ficar inacessível em telas pequenas.

## Estratégia
- **Particionamento de equivalência:** nomes preenchidos e vazios; quantidades válidas e inválidas.
- **Valores-limite:** 0 e 100 para o intervalo permitido de 1 a 99.
- **Testes positivos:** consulta, cadastro e histórico.
- **Testes negativos:** campos vazios, quantidades inválidas, pedido sem item.
- **Regressão:** persistência temporária, estados e viewport de 390 px.
- **Exploratório:** mudança de mesa com rascunho pendente.

## Ambiente e execução
Chromium headless, Linux, Python 3.13 e Playwright 1.57.0. O HTML, CSS e JavaScript são injetados localmente em uma página isolada, sem servidor. Os testes devem verificar resultados, não apenas carregar a página.

## Critério de saída
Cada caso automatizado recebe resultado **Aprovado** apenas após execução sem falhas. Achados exploratórios são registrados com passos, resultado observado e impacto; não contam como testes aprovados. Não foi medida a cobertura total de código.
