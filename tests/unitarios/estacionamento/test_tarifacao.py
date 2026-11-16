import pytest

from app.estacionamento.tarifacao import calcular_valor_vaga


def test_horas_zero():
    assert calcular_valor_vaga(0) == 0.0


def test_horas_negativas():
    assert calcular_valor_vaga(-1) == 0.0


def test_permanencia_de_uma_hora():
    assert calcular_valor_vaga(1) == 4.0


def test_permanencia_de_duas_horas():
    assert calcular_valor_vaga(2) == 8.0


def test_limite_de_quatro_horas():
    assert calcular_valor_vaga(4) == 16.0


def test_permanencia_acima_de_quatro_horas():
    assert calcular_valor_vaga(5) == 18.5


def test_permanencia_de_oito_horas():
    assert calcular_valor_vaga(8) == 26.0


def test_desconto_aluno():
    assert calcular_valor_vaga(2, "aluno") == 4.0


def test_desconto_aluno_com_espacos_e_maiusculas():
    assert calcular_valor_vaga(2, " ALUNO ") == 4.0


def test_desconto_aluno_permanencia_longa():
    assert calcular_valor_vaga(8, "aluno") == 13.0


def test_desconto_professor():
    assert calcular_valor_vaga(8, "professor") == 18.2


def test_perfil_visitante_sem_desconto():
    assert calcular_valor_vaga(2, "visitante") == 8.0


def test_perfil_desconhecido_sem_desconto():
    assert calcular_valor_vaga(2, "outro") == 8.0


def test_teto_maximo_diario():
    assert calcular_valor_vaga(24, "visitante") == 50.0
