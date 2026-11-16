# Revisão Prática de QTS (4º Bimestre): Ciclo TDD Completo

## Estrutura do Projeto

- `tests/unitarios/estacionamento/test_tarifacao.py`: arquivo onde você escreverá os testes unitários antes do código de produção.
- `app/estacionamento/tarifacao.py`: arquivo que você criará na fase Green para implementar a função `calcular_tarifa_estacionamento`.
- `prints/`: pasta onde você salvará as 6 capturas de tela das etapas (`Red`, `Green`, `Refactor`, `Novo Red`, `Novo Green` e `Novo Refactor`) demonstrando o editor com o código da etapa e o terminal com a saída do `pytest`.

## Inicialização do Git e Commits Semânticos

Inicialize o repositório Git local na raiz do projeto:

```bash
git init
git add .
git commit -m "chore: estrutura inicial do projeto"
```

Ao final de cada uma das 6 etapas do ciclo TDD, execute 1 commit semântico com a mensagem indicada no guia (`test:`, `feat:` ou `refactor:`).

## Comando para Execução da Suíte de Testes

No terminal integrado aberto na raiz do projeto, execute:

```bash
uv run pytest -v
```

