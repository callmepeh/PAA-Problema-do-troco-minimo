# 🪙 Troco Mínimo — Programação Dinâmica vs Recursivo

Este repositório contém a implementação do algoritmo do **Troco Mínimo (Coin Change)** utilizando duas abordagens:

1. **Versão Recursiva Padrão**
2. **Versão com Programação Dinâmica (Bottom-Up)**

O objetivo é comparar o **desempenho**, o **consumo de memória** e analisar metodologicamente as diferenças entre as abordagens.

---

## 📌 Contexto
O problema do Troco Mínimo consiste em:
> Dado um valor `V` e um conjunto de moedas com valores `{m1, m2, ..., mk}`, encontrar **o menor número de moedas** necessárias para formar `V`.

Exemplo:
- moedas = `{1, 5, 10, 25}`
- valor = `30`
- solução ótima = `25 + 5` → **2 moedas**

Este problema é clássico em **Programação Dinâmica**, especialmente quando:
- há muitas combinações possíveis
- há subproblemas sobrepostos

---

## 🧩 Estrutura do Projeto

