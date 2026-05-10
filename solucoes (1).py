"""
🤖 Resolvendo Algoritmos em Python com IA
==========================================
Projeto DIO - Explorando GitHub Copilot e IAs para desenvolvimento
Autor: Desenvolvido com auxílio de IA
"""

# ─────────────────────────────────────────────
# 1. VERIFICADOR DE NÚMERO PRIMO
# ─────────────────────────────────────────────
def eh_primo(n: int) -> bool:
    """
    Verifica se um número é primo.
    
    Abordagem: teste de divisibilidade até raiz quadrada de n.
    Complexidade: O(√n)
    
    Exemplo:
        >>> eh_primo(7)
        True
        >>> eh_primo(10)
        False
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


# ─────────────────────────────────────────────
# 2. SEQUÊNCIA DE FIBONACCI
# ─────────────────────────────────────────────
def fibonacci(n: int) -> list[int]:
    """
    Gera os primeiros n termos da sequência de Fibonacci.
    
    Abordagem: iterativa com memoização implícita.
    Complexidade: O(n) tempo, O(n) espaço.
    
    Exemplo:
        >>> fibonacci(8)
        [0, 1, 1, 2, 3, 5, 8, 13]
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]
    
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


# ─────────────────────────────────────────────
# 3. BUSCA BINÁRIA
# ─────────────────────────────────────────────
def busca_binaria(lista: list, alvo: int) -> int:
    """
    Encontra o índice de um elemento em uma lista ordenada.
    
    Abordagem: divisão e conquista.
    Complexidade: O(log n)
    
    Retorna:
        Índice do elemento, ou -1 se não encontrado.
    
    Exemplo:
        >>> busca_binaria([1, 3, 5, 7, 9, 11], 7)
        3
    """
    esquerda, direita = 0, len(lista) - 1
    
    while esquerda <= direita:
        meio = (esquerda + direita) // 2
        if lista[meio] == alvo:
            return meio
        elif lista[meio] < alvo:
            esquerda = meio + 1
        else:
            direita = meio - 1
    
    return -1


# ─────────────────────────────────────────────
# 4. ORDENAÇÃO POR BOLHA (BUBBLE SORT)
# ─────────────────────────────────────────────
def bubble_sort(lista: list) -> list:
    """
    Ordena uma lista usando o algoritmo Bubble Sort.
    
    Abordagem: comparações consecutivas com troca.
    Complexidade: O(n²) pior caso, O(n) melhor caso (lista já ordenada).
    
    Exemplo:
        >>> bubble_sort([64, 34, 25, 12, 22, 11, 90])
        [11, 12, 22, 25, 34, 64, 90]
    """
    arr = lista.copy()
    n = len(arr)
    
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                trocou = True
        if not trocou:
            break  # Otimização: lista já ordenada
    
    return arr


# ─────────────────────────────────────────────
# 5. ANAGRAMA
# ─────────────────────────────────────────────
def sao_anagramas(s1: str, s2: str) -> bool:
    """
    Verifica se duas strings são anagramas entre si.
    
    Abordagem: comparação de frequência de caracteres.
    Complexidade: O(n log n)
    
    Exemplo:
        >>> sao_anagramas("listen", "silent")
        True
        >>> sao_anagramas("hello", "world")
        False
    """
    s1 = s1.lower().replace(" ", "")
    s2 = s2.lower().replace(" ", "")
    return sorted(s1) == sorted(s2)


# ─────────────────────────────────────────────
# 6. PALÍNDROMO
# ─────────────────────────────────────────────
def eh_palindromo(texto: str) -> bool:
    """
    Verifica se uma string é um palíndromo.
    
    Abordagem: dois ponteiros (início e fim).
    Complexidade: O(n)
    
    Exemplo:
        >>> eh_palindromo("racecar")
        True
        >>> eh_palindromo("A man a plan a canal Panama")
        True
    """
    texto = "".join(c.lower() for c in texto if c.isalnum())
    return texto == texto[::-1]


# ─────────────────────────────────────────────
# 7. FATORIAL (RECURSIVO)
# ─────────────────────────────────────────────
def fatorial(n: int) -> int:
    """
    Calcula o fatorial de n de forma recursiva.
    
    Abordagem: recursão com caso base.
    Complexidade: O(n)
    
    Exemplo:
        >>> fatorial(5)
        120
        >>> fatorial(0)
        1
    """
    if n < 0:
        raise ValueError("Fatorial não definido para números negativos.")
    if n == 0 or n == 1:
        return 1
    return n * fatorial(n - 1)


# ─────────────────────────────────────────────
# 8. MAIOR SUBARRAY CONTÍGUO (Kadane's Algorithm)
# ─────────────────────────────────────────────
def maior_subarray(nums: list[int]) -> tuple[int, list[int]]:
    """
    Encontra o subarray contíguo com a maior soma.
    
    Abordagem: Algoritmo de Kadane.
    Complexidade: O(n)
    
    Retorna:
        (soma_maxima, subarray)
    
    Exemplo:
        >>> maior_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])
        (6, [4, -1, 2, 1])
    """
    if not nums:
        return 0, []
    
    max_soma = atual_soma = nums[0]
    inicio = fim = temp_inicio = 0
    
    for i in range(1, len(nums)):
        if atual_soma + nums[i] < nums[i]:
            atual_soma = nums[i]
            temp_inicio = i
        else:
            atual_soma += nums[i]
        
        if atual_soma > max_soma:
            max_soma = atual_soma
            inicio = temp_inicio
            fim = i
    
    return max_soma, nums[inicio:fim + 1]


# ─────────────────────────────────────────────
# 9. CONTA PALAVRAS
# ─────────────────────────────────────────────
def contar_palavras(texto: str) -> dict[str, int]:
    """
    Conta a frequência de cada palavra em um texto.
    
    Abordagem: dicionário de contagem.
    Complexidade: O(n)
    
    Exemplo:
        >>> contar_palavras("o gato e o cachorro e o gato")
        {'o': 3, 'gato': 2, 'e': 2, 'cachorro': 1}
    """
    palavras = texto.lower().split()
    contagem: dict[str, int] = {}
    for palavra in palavras:
        palavra = palavra.strip(".,!?;:")
        contagem[palavra] = contagem.get(palavra, 0) + 1
    return dict(sorted(contagem.items(), key=lambda x: x[1], reverse=True))


# ─────────────────────────────────────────────
# 10. CONVERSÃO DE BASE NUMÉRICA
# ─────────────────────────────────────────────
def converter_base(numero: int, base: int) -> str:
    """
    Converte um número inteiro para outra base (2 a 16).
    
    Abordagem: divisões sucessivas.
    Complexidade: O(log n)
    
    Exemplo:
        >>> converter_base(255, 16)
        'FF'
        >>> converter_base(10, 2)
        '1010'
    """
    if numero == 0:
        return "0"
    if not (2 <= base <= 16):
        raise ValueError("Base deve estar entre 2 e 16.")
    
    digitos = "0123456789ABCDEF"
    resultado = ""
    negativo = numero < 0
    numero = abs(numero)
    
    while numero > 0:
        resultado = digitos[numero % base] + resultado
        numero //= base
    
    return ("-" + resultado) if negativo else resultado


# ─────────────────────────────────────────────
# DEMONSTRAÇÃO
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  🤖 Algoritmos Python com Auxílio de IA")
    print("=" * 55)

    print("\n📌 1. Números Primos até 30:")
    primos = [n for n in range(2, 31) if eh_primo(n)]
    print(f"   {primos}")

    print("\n📌 2. Fibonacci (10 termos):")
    print(f"   {fibonacci(10)}")

    print("\n📌 3. Busca Binária:")
    lista_ord = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    idx = busca_binaria(lista_ord, 23)
    print(f"   Buscando 23 em {lista_ord}")
    print(f"   → Encontrado no índice: {idx}")

    print("\n📌 4. Bubble Sort:")
    desordenada = [64, 34, 25, 12, 22, 11, 90]
    print(f"   Antes: {desordenada}")
    print(f"   Depois: {bubble_sort(desordenada)}")

    print("\n📌 5. Anagramas:")
    pares = [("listen", "silent"), ("hello", "world"), ("Astronomer", "Moon starer")]
    for a, b in pares:
        print(f"   '{a}' e '{b}' → {sao_anagramas(a, b)}")

    print("\n📌 6. Palíndromos:")
    testes = ["racecar", "hello", "A man a plan a canal Panama"]
    for t in testes:
        print(f"   '{t}' → {eh_palindromo(t)}")

    print("\n📌 7. Fatorial:")
    for n in [0, 1, 5, 10]:
        print(f"   {n}! = {fatorial(n)}")

    print("\n📌 8. Maior Subarray (Kadane):")
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    soma, sub = maior_subarray(arr)
    print(f"   Array: {arr}")
    print(f"   → Maior soma: {soma}, Subarray: {sub}")

    print("\n📌 9. Contagem de Palavras:")
    texto = "python é incrível python e ia são o futuro da ia"
    freq = contar_palavras(texto)
    print(f"   Texto: '{texto}'")
    print(f"   → {freq}")

    print("\n📌 10. Conversão de Base:")
    exemplos = [(255, 16), (10, 2), (42, 8), (100, 3)]
    for num, base in exemplos:
        print(f"   {num} em base {base} → {converter_base(num, base)}")

    print("\n" + "=" * 55)
    print("  ✅ Todos os algoritmos executados com sucesso!")
    print("=" * 55)
