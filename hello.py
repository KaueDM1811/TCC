def eh_primo(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def numero_triangular(n):
    return n * (n + 1) // 2


def primos_ate(n):
    return [i for i in range(2, n + 1) if eh_primo(i)]


def calcular_quadrado_com_metodo(base):
    print(f"\n=== Cálculo de {base}² ===\n")

    # Passo 1: triangular anterior
    triangular = numero_triangular(base - 1)
    print(f"1) Número triangular de {base - 1}: {triangular}")

    # Passo 2: fórmula (2 × triangular) + base
    resultado = (2 * triangular) + base
    print(f"2) (2 × {triangular}) + {base} = {resultado}")



def numero_triangular(n):
    return n * (n + 1) // 2


def explicar_origem(base):
    print("3) Origem do número base:")
    print(f"   O número base ({base}) foi fornecido diretamente pelo usuário.")
    print("   Ele representa o valor que queremos elevar ao quadrado.\n")

    print("4) Por que usar (base - 1)?")
    print(f"   Para calcular {base}² usando soma acumulada, usamos o número anterior: {base - 1}")
    print("   Isso ocorre porque:")
    print("   - O número triangular soma todos os inteiros até (n - 1)")
    print("   - Essa soma representa o acúmulo necessário para construir o quadrado\n")

    triangular = numero_triangular(base - 1)

    print(f"   Número triangular de {base - 1}: {triangular}")
    print("   Esse valor representa:")
    print(f"   1 + 2 + 3 + ... + {base - 1} = {triangular}\n")

    return triangular


def calcular_quadrado_com_metodo(base):
    print(f"\n=== Cálculo de {base}² ===\n")

    # Passo 1
    triangular = numero_triangular(base - 1)
    print(f"1) Número triangular de {base - 1}: {triangular}")

    # Passo 2
    resultado = (2 * triangular) + base
    print(f"2) (2 × {triangular}) + {base} = {resultado}\n")

    # Passo 3 e 4 (explicação detalhada)
    explicar_origem(base)

    # Passo 5
    real = base ** 2
    print(f"5) Resultado real ({base}²) = {real}")

    # Comparação
    print("\n=== Comparação ===")
    print(f"Seu método: {resultado}")
    print(f"Potência real: {real}")

    if resultado == real:
        print("✔ Os resultados são iguais!")
    else:
        print("✖ Há diferença entre os resultados.")

    return resultado


# =========================
# EXECUÇÃO
# =========================

try:
    entrada = int(input("Digite um número para calcular o quadrado: "))
    calcular_quadrado_com_metodo(entrada)
except ValueError:
    print("Por favor, digite um número inteiro válido.")