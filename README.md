# Sabor da Casa

Front-end desenvolvido para o trabalho da faculdade, com consulta de mesas e cadastro de pedidos.

**[Acessar o sistema pelo GitHub Pages](https://luan-sz.github.io/sabor-da-casa/)**

> O link depende da ativação do GitHub Pages. Também é possível executar o projeto localmente.

## Funcionalidades

- Consulta das 12 mesas de exemplo, com indicação de livre ou ocupada.
- Seleção de mesa e visualização dos pedidos cadastrados.
- Cadastro de pedidos com itens, quantidades e observações.
- Validação dos campos e atualização da situação da mesa na tela.

## Testes e qualidade

Além das funcionalidades do front-end, o repositório inclui uma [pasta de QA](qa/README.md) com plano de testes, 12 cenários automatizados com Playwright, relatório de execução e registro de um achado de usabilidade.

## Como executar

1. Baixe o projeto pelo botão **Code > Download ZIP** ou clone o repositório.
2. Extraia os arquivos, se necessário.
3. Abra o arquivo `index.html` no navegador.

Não é necessário instalar dependências.

## Tecnologias

HTML, CSS e JavaScript.

## Observações

Esta entrega contempla apenas o front-end, sem integração com banco de dados ou API. Os pedidos cadastrados ficam na memória durante o uso e são perdidos ao atualizar a página.
