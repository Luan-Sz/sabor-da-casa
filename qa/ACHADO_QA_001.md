# QA-001 — Rascunho permanece após troca de mesa

**Identificação:** 30/11/2026, teste exploratório em Chromium  
**Classificação:** risco de usabilidade / atribuição de pedido  
**Prioridade sugerida:** média  
**Situação:** reproduzido, sem correção aplicada nesta etapa.

## Passos de reprodução
1. Abrir o protótipo com a mesa 01 selecionada.
2. Digitar `Café teste QA` e clicar em **Adicionar item**.
3. Selecionar a mesa 03 sem cadastrar o pedido.
4. Observar que o rascunho continua, agora com **Mesa 03** indicada no formulário.
5. Clicar em **Cadastrar pedido**.

## Resultado observado
A mensagem foi **“Pedido #004 cadastrado para a Mesa 03.”**. A mesa 01 permaneceu livre e a 03 passou a ocupada, mesmo que o item tenha sido adicionado quando a mesa 01 estava selecionada. Não houve aviso na troca.

## Risco e proposta
O usuário pode interpretar que o rascunho pertence à mesa em que foi iniciado. Isso permite atribuição acidental à mesa errada. Antes de implementar a correção, alinhar com a equipe se o rascunho deve ser separado por mesa ou se a troca precisa exigir confirmação.

## Evidência
Resultado reproduzido na versão de 30/11/2026 e registrado em execução local. Uma captura da tela após a reprodução está disponível no pacote de evidências para download. Não é um incidente de produção.
