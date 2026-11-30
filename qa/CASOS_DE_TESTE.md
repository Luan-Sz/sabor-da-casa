# Matriz de casos de teste

Os 12 cenários estão automatizados em [test_sabor_da_casa.py](tests/test_sabor_da_casa.py).

| ID | Cenário | Resultado esperado |
|---|---|---|
| CT-01 | Abrir a interface | 12 mesas, 9 livres e 3 ocupadas (02, 05 e 09) |
| CT-02 | Selecionar mesa ocupada 05 | Histórico com o pedido de exemplo |
| CT-03 | Cadastrar pedido na mesa 01 | Confirmação, histórico atualizado, 4 mesas ocupadas |
| CT-04 | Adicionar dois itens, remover um e registrar observação | Somente item mantido e observação aparecem no pedido |
| CT-05 | Nome do item só com espaços | Erro; item não adicionado |
| CT-06 | Quantidade 0 | Erro; item não adicionado |
| CT-07 | Quantidade 100 | Erro; item não adicionado |
| CT-08 | Quantidade 1,5 | Erro; exige inteiro de 1 a 99 |
| CT-09 | Confirmar sem itens | Erro; nenhum pedido criado |
| CT-10 | Cadastrar e reinicializar o navegador | Dados voltam ao estado ilustrativo, sem persistência |
| CT-11 | Inserir texto que parece tag HTML no nome | Conteúdo exibido como texto; nenhum HTML executado |
| CT-12 | Abrir viewport de 390 px | Sem rolagem horizontal e com 12 mesas |

**Teste exploratório EX-01:** trocar de mesa com itens ainda não cadastrados. O risco observado está em [ACHADO_QA_001.md](ACHADO_QA_001.md) e não foi considerado caso aprovado.

Os resultados efetivamente registrados estão em [RELATORIO_EXECUCAO_2026-11-30.md](RELATORIO_EXECUCAO_2026-11-30.md).
