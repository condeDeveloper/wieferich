"""Base 2 ate 10^8 e as bases 2 a 100 ate 10^6, rodados uma vez no job das tabelas.

    pytest -m pesado
"""

import pytest

from wieferich.medidas import achados, aditividade, distribuicao, menores, por_faixa, previsao, qui_quadrado
from wieferich.nucleo import wieferich

pytestmark = pytest.mark.pesado

N = 10 ** 6


def test_base_2_ate_cem_milhoes():
    assert wieferich(2, 10 ** 8) == [1093, 3511]


def test_menores_ate_um_milhao():
    assert [a for a, m, oeis in menores(46, N) if m != oeis] == [34]


def test_achados_contra_o_acaso_ate_um_milhao():
    assert achados(100, N) == 231
    assert round(previsao(100, N), 1) == 241.2
    assert por_faixa(100, N)[N][0] == 13


def test_distribuicao_ate_um_milhao():
    d = distribuicao(2, N)
    assert d == [8014, 7825, 7774, 7893, 7893, 7865, 7863, 7874, 7770, 7726]
    assert round(qui_quadrado(d), 2) == 7.61


def test_aditividade_ate_vinte_mil():
    assert aditividade(20000, 10) == (101705, 0)
