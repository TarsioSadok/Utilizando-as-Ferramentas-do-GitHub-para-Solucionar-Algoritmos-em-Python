# 🤖 Resolvendo Algoritmos em Python com Auxílio de IA

> Projeto desenvolvido para o Bootcamp da **DIO (Digital Innovation One)** — explorando como ferramentas de IA como o **GitHub Copilot** aceleram o desenvolvimento de algoritmos em Python.

---

## 📌 Sobre o Projeto

Este repositório apresenta **10 algoritmos clássicos** implementados em Python, desenvolvidos com o apoio de Inteligência Artificial. O objetivo é demonstrar como ferramentas como o GitHub Copilot podem:

- **Acelerar** a escrita de código com sugestões inteligentes
- **Melhorar** a qualidade com boas práticas e docstrings automáticas
- **Educar** ao explicar a lógica por trás de cada solução
- **Aumentar** a produtividade sem comprometer o aprendizado

---

## 🧠 Algoritmos Implementados

| # | Algoritmo | Complexidade | Técnica |
|---|-----------|:------------:|---------|
| 1 | Verificador de Número Primo | O(√n) | Divisibilidade |
| 2 | Sequência de Fibonacci | O(n) | Iteração |
| 3 | Busca Binária | O(log n) | Divisão e Conquista |
| 4 | Bubble Sort | O(n²) | Ordenação por Comparação |
| 5 | Verificador de Anagrama | O(n log n) | Frequência de Caracteres |
| 6 | Verificador de Palíndromo | O(n) | Dois Ponteiros |
| 7 | Fatorial Recursivo | O(n) | Recursão |
| 8 | Maior Subarray (Kadane) | O(n) | Programação Dinâmica |
| 9 | Contador de Palavras | O(n) | Dicionário de Frequência |
| 10 | Conversor de Base Numérica | O(log n) | Divisões Sucessivas |

---

## 📂 Estrutura do Repositório

```
📦 dio-copilot-python/
├── 📁 algoritmos/
│   └── solucoes.py        # Implementação completa dos 10 algoritmos
├── 📄 README.md           # Este arquivo
└── 📄 LICENSE
```

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.10 ou superior

### Passos

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/dio-copilot-python.git

# 2. Entre na pasta do projeto
cd dio-copilot-python

# 3. Execute os algoritmos
python algoritmos/solucoes.py
```

### Exemplo de Saída

```
=======================================================
  🤖 Algoritmos Python com Auxílio de IA
=======================================================

📌 1. Números Primos até 30:
   [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

📌 2. Fibonacci (10 termos):
   [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

📌 3. Busca Binária:
   Buscando 23 em [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
   → Encontrado no índice: 5

...

✅ Todos os algoritmos executados com sucesso!
```

---

## 🤖 Como o GitHub Copilot Ajudou

Durante o desenvolvimento deste projeto, o GitHub Copilot foi utilizado para:

### ✅ Sugestão de Docstrings
O Copilot automaticamente sugeria documentação padronizada com exemplos de uso, tipos de parâmetros e retorno, tornando o código mais legível e profissional.

### ✅ Otimização de Algoritmos
Ao começar a escrever um Bubble Sort simples, o Copilot sugeriu a otimização com a flag `trocou`, que interrompe o loop quando a lista já está ordenada — reduzindo o tempo no melhor caso para O(n).

### ✅ Tratamento de Casos Extremos
O Copilot frequentemente sugeria tratamento de casos como listas vazias, números negativos e entradas inválidas, que seriam facilmente esquecidos em uma primeira versão.

### ✅ Nomes e Estrutura
Sugestões de nomes de variáveis descritivos (`esquerda`, `direita`, `meio` em vez de `l`, `r`, `m`) tornaram o código mais legível.

---

## 📊 Conceitos de Complexidade

```
O(1)       → Constante  — ideal, independe do tamanho da entrada
O(log n)   → Logarítmica — muito eficiente (Busca Binária)
O(n)       → Linear     — proporcional ao tamanho (Fibonacci)
O(n log n) → Log-Linear — eficiente para ordenação
O(n²)      → Quadrática — aceitável para entradas pequenas (Bubble Sort)
```

---

## 🛠️ Tecnologias Utilizadas

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub Copilot](https://img.shields.io/badge/GitHub_Copilot-IA-000000?style=for-the-badge&logo=github&logoColor=white)
![DIO](https://img.shields.io/badge/DIO-Bootcamp-E8272C?style=for-the-badge)

---

## 📚 Aprendizados

- Como usar IA como **pair programmer**, não como substituto do pensamento crítico
- A importância de **revisar e entender** as sugestões geradas pela IA
- Algoritmos clássicos e suas **aplicações práticas**
- Documentação de código com **docstrings** e **type hints**
- Análise de **complexidade de tempo e espaço**

---

## 🔗 Referências

- [Repositório Original da Instrutora](https://github.com/alinealien/resolvendo-codigos-py-copilot)
- [GitHub Copilot Docs](https://docs.github.com/en/copilot)
- [Python Documentation](https://docs.python.org/3/)
- [Big-O Cheat Sheet](https://www.bigocheatsheet.com/)

---

## 👩‍💻 Autor

Feito com 💙 e IA durante o Bootcamp da [DIO](https://www.dio.me/)

---

*"A IA não substitui o programador — ela amplifica o que o programador já sabe."*
