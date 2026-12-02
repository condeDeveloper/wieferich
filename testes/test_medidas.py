"""Os numeros do README, presos. Todos sairam do medidor antes de entrar aqui."""

from wieferich import juiz
from wieferich.medidas import achados, aditividade, distribuicao, menores, por_faixa, potencias, previsao, qui_quadrado

N = 10 ** 5


def test_o_menor_de_cada_base_bate_com_a_oeis_fora_o_34():
    m = menores(46, N)
    assert [a for a, mm, oeis in m if mm != oeis] == [34]
    assert dict((a, mm) for a, mm, _ in m)[34] is None
    assert juiz.A039951[34] == 46145917691


def test_achados_contra_o_acaso():
    assert achados(100, N) == 218
    assert round(previsao(100, N), 1) == 223.2


def test_por_faixa():
    f = por_faixa(100, N)
    assert [a for a, _ in f.values()] == [73, 45, 35, 34, 31]
    assert sum(a for a, _ in f.values()) == 218


def test_distribuicao_do_quociente_de_2():
    d = distribuicao(2, N)
    assert d == [965, 950, 976, 934, 938, 919, 1000, 986, 974, 949]
    assert sum(d) == 9591  # os primos ate 10^5, menos o 2
    assert round(qui_quadrado(d), 2) == 6.05


def test_a_regra_do_logaritmo_nao_falha():
    assert aditividade(2000, 10) == (13550, 0)


def test_as_potencias_perfeitas_seguem_a_regra():
    p = potencias(100, N)
    assert [a for a, *_ in p] == [4, 8, 9, 16, 25, 27, 32, 36, 49, 64, 81, 100]
    assert all(prev == med for *_, prev, med in p)


def test_8_herda_o_3_e_32_herda_o_5():
    p = {a: med for a, _, _, _, med in potencias(100, N)}
    assert p[8] == 3 and p[32] == 5 and p[64] == 3
