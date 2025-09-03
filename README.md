# Sisbank

Aplicativo que simula operações bancárias básicas: depósitos, saques e exibição de extrato. Desenvolvido para o desafio de desenvolvimento do bootcamp de programação Python da Suzando realizado pela DIO.

## Visão Geral

O programa apresenta um menu interativo no terminal e permite:

- Depositar valores na conta
- Sacar valores respeitando limites e saldo
- Exibir o extrato de movimentações e o saldo atual
- Encerrar a aplicação

## Regras de Negócio

- Depósito:
  - Aceita apenas valores positivos.

- Saque:
  - Não pode exceder o saldo disponível.
  - Limite máximo por saque: R$ 500,00.
  - Máximo de 3 saques por sessão de execução.
  - Aceita apenas valores positivos.

- Extrato:
  - Mostra todas as movimentações (depósitos e saques) e o saldo atual.
  - Indica quando não houve movimentações.

## Requisitos

- Python 3.8 ou superior.

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)