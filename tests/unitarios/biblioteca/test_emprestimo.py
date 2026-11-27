import pytest
from app.biblioteca.emprestimo import calcular_multa_atraso;

def test_limite_de_fronteira_minimo():
    resultado = calcular_multa_atraso(0.0)
    assert round (resultado,2 ) == 0.00


def test_limite_de_fronteira_um():
    resultado = calcular_multa_atraso(1)
    assert round (resultado,2 ) == 1.5

    
def test_limite_de_fronteira_sete():
    resultado = calcular_multa_atraso(7)
    assert round (resultado,2 ) == 10.500


def test_limite_de_fronteira_maximo():
    resultado = calcular_multa_atraso(8)
    assert round (resultado,2 ) == 29.000


def test_atraso_leve():
    resultado = calcular_multa_atraso(4)
    assert round (resultado,2 )== 6.00


def test_atraso_prolongado():
    resultado = calcular_multa_atraso(10)
    assert round (resultado,2 ) == 35.00


def test_desconto_professor_um():
    resultado = calcular_multa_atraso(4, "professor")
    assert resultado == 3


def test_desconto_professor_sintaxe():
    resultado = calcular_multa_atraso(10, "PROFESSOR")
    assert resultado == 17.5


def test_desconto_funcionario():
    resultado = calcular_multa_atraso(10, "funcionario")
    assert resultado == 28.0


def test_desconto_maximo_aluno():
    resultado = calcular_multa_atraso(25, "aluno")
    assert resultado == 60.0










# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

