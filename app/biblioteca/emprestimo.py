LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA = 5.00

DESCONTO_PROFESSOR = 0.50
DESCONTO_FUNCIONARIO = 0.20
LIMITE_MULTA = 60.00


def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:

    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= LIMITE_ATRASO_LEVE:
        multa = dias_atraso * VALOR_DIARIA_LEVE
    else:
        multa = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA

    perfil_leitor = perfil_leitor.strip().lower()

    if perfil_leitor == "professor":
        multa *= (1 - DESCONTO_PROFESSOR)

    elif perfil_leitor == "funcionario":
        multa *= (1 - DESCONTO_FUNCIONARIO)
    multa = min(multa, LIMITE_MULTA)

    return round(multa, 2)
