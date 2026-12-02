"""Os juizes: a potencia inteira e a soma de Eisenstein, sem pow modular.

1. A potencia inteira. Calcula a^(p-1) como inteiro de verdade (milhares de
   algarismos), subtrai 1 e divide por p. Lento, mas e a definicao crua.

2. A soma de Eisenstein (1850). Para p primo impar,

       2 q_p(2) = 1 - 1/2 + 1/3 - ... - 1/(p-1)   (mod p)

   com os inversos modulo p tirados da recorrencia inv(k) = -(p // k) inv(p % k),
   que nao usa exponenciacao. Nao tem potencia de 2 nenhuma na conta, e mesmo
   assim acha o 1093 e o 3511.

A tabela da OEIS (A039951, o menor primo de Wieferich de cada base) foi copiada
por programa do b-file.
"""

# A039951: o menor primo de Wieferich da base n
A039951 = {1: 2, 2: 1093, 3: 11, 4: 1093, 5: 2, 6: 66161, 7: 5, 8: 3, 9: 2, 10: 3, 11: 71, 12: 2693, 13: 2, 14: 29, 15: 29131, 16: 1093, 17: 2, 18: 5, 19: 3, 20: 281, 21: 2, 22: 13, 23: 13, 24: 5, 25: 2, 26: 3, 27: 11, 28: 3, 29: 2, 30: 7, 31: 7, 32: 5, 33: 2, 34: 46145917691, 35: 3, 36: 66161, 37: 2, 38: 17, 39: 8039, 40: 11, 41: 2, 42: 23, 43: 5, 44: 3, 45: 2, 46: 3}

# A001220: os primos de Wieferich da base 2 conhecidos
A001220 = [1093, 3511]


def quociente_pela_potencia(a, p):
    """q_p(a) pela definicao: o inteiro a^(p-1) - 1, dividido por p, modulo p."""
    m = a ** (p - 1) - 1
    assert m % p == 0
    return (m // p) % p


def inversos(p):
    """inv[k] = 1/k modulo p, de 1 a p-1, sem exponenciacao."""
    inv = [0, 1] + [0] * (p - 2)
    for k in range(2, p):
        inv[k] = (-(p // k) * inv[p % k]) % p
    return inv


def quociente_de_2_por_eisenstein(p):
    """q_p(2) pela soma alternada dos inversos. p primo impar."""
    inv = inversos(p)
    s = 0
    for k in range(1, p):
        s += inv[k] if k % 2 else -inv[k]
    # 2 q = s  =>  q = s * inv(2)
    return (s % p) * inv[2] % p


def crivo_por_divisao(n):
    """Os primos ate n por divisao por tentativa."""
    r = []
    for m in range(2, n + 1):
        if all(m % p for p in r if p * p <= m):
            r.append(m)
    return r
