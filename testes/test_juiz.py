"""A potencia inteira e a soma de Eisenstein contra o pow modular."""

from wieferich import juiz
from wieferich.nucleo import primos, quociente, wieferich


def test_crivo_contra_divisao():
    assert list(primos(5000)) == juiz.crivo_por_divisao(5000)


def test_potencia_inteira_em_varias_bases():
    for p in juiz.crivo_por_divisao(1200):
        for a in (2, 3, 5, 6, 10, 15, 46):
            if a % p:
                assert juiz.quociente_pela_potencia(a, p) == quociente(a, p)


def test_eisenstein_ate_vinte_mil():
    for p in juiz.crivo_por_divisao(20000)[1:]:
        assert juiz.quociente_de_2_por_eisenstein(p) == quociente(2, p)


def test_eisenstein_acha_1093_e_3511_sem_potencia_de_2():
    zeros = [p for p in juiz.crivo_por_divisao(4000)[1:] if juiz.quociente_de_2_por_eisenstein(p) == 0]
    assert zeros == juiz.A001220


def test_inversos():
    inv = juiz.inversos(13)
    assert all(k * inv[k] % 13 == 1 for k in range(1, 13))


def test_a_oeis_da_base_2():
    assert wieferich(2, 10 ** 5) == juiz.A001220
