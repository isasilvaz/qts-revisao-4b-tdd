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