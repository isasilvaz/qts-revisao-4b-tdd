HORAS_MAX_CURTAS = 4
TARIFA_HORA_CURTA = 4.00
TARIFA_HORA_LONGA = 2.50
TAXA_ADMINISTRATIVA = 6.00


def calcular_valor_vaga(horas: int, perfil_usuario: str = "visitante") -> float:

    if horas <= 0:
        return 0.0

    perfil_usuario = perfil_usuario.strip().lower()

    if horas <= HORAS_MAX_CURTAS:
        valor = horas * TARIFA_HORA_CURTA

    else:
        valor = (horas * TARIFA_HORA_LONGA) + TAXA_ADMINISTRATIVA

    if perfil_usuario == "aluno":
        valor = valor * 0.50

    elif perfil_usuario == "professor":
        valor = valor * 0.70

    valor = min(valor, 50.00)

    return round(valor, 2)
