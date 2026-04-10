from fastapi import FastAPI

app = FastAPI()


def numero_triangular(n):
    return n * (n + 1) // 2


def montar_resposta(base):
    triangular = numero_triangular(base - 1)
    resultado = (2 * triangular) + base
    real = base ** 2

    return {
        "entrada_usuario": base,
        "explicacao": {
            "origem_base": f"O número {base} foi fornecido pelo usuário para calcular o quadrado.",
            "uso_n_menos_1": f"Usamos {base - 1} porque o número triangular soma de 1 até (n-1), representando o acúmulo progressivo.",
        },
        "passos": {
            "triangular": {
                "formula": f"T({base - 1}) = ({base - 1} * {base}) / 2",
                "valor": triangular
            },
            "calculo": {
                "formula": f"(2 * {triangular}) + {base}",
                "resultado": resultado
            }
        },
        "resultado_final": {
            "metodo": resultado,
            "potencia_real": real,
            "iguais": resultado == real
        }
    }


# =========================
# ROTA PRINCIPAL
# =========================

@app.get("/quadrado/{numero}")
def calcular(numero: int):
    return montar_resposta(numero)