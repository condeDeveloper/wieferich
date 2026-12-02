"""O quociente de Fermat e os primos de Wieferich, em casos que se conferem de cabeca."""

from wieferich.nucleo import crivo, eh_wieferich, menor, primos, quociente, todas_as_bases, wieferich


def test_crivo():
    assert list(primos(30)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert sum(crivo(1000)) == 168


def test_quociente_pequeno():
    # 2^4 - 1 = 15 = 5 x 3, e 3 mod 5 = 3
    assert quociente(2, 5) == 3
    # 3^4 - 1 = 80 = 5 x 16, e 16 mod 5 = 1
    assert quociente(3, 5) == 1


def test_1093_e_3511():
    assert eh_wieferich(2, 1093) and eh_wieferich(2, 3511)
    assert not eh_wieferich(2, 1091)
    assert quociente(2, 1093) == 0


def test_base_2_ate_cem_mil():
    assert wieferich(2, 10 ** 5) == [1093, 3511]


def test_base_3_ate_cem_mil():
    # o proximo, 1006003, passa de cem mil
    assert wieferich(3, 10 ** 5) == [11]
    assert eh_wieferich(3, 1006003)


def test_p_que_divide_a_base_nao_conta():
    assert not eh_wieferich(10, 2) and not eh_wieferich(10, 5)
    assert menor(10, 1000) == 3


def test_base_5_tem_o_2():
    # 5^1 - 1 = 4, multiplo de 2^2
    assert menor(5, 100) == 2


def test_todas_as_bases_bate_com_uma_por_vez():
    r = todas_as_bases(range(2, 21), 20000)
    for a in range(2, 21):
        assert r[a] == wieferich(a, 20000)


def test_menor_sem_resposta():
    assert menor(2, 1000) is None
