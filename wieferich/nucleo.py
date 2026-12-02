"""Primos de Wieferich e o quociente de Fermat, em qualquer base.

Pelo pequeno teorema de Fermat, a^(p-1) - 1 e multiplo de p sempre que p nao
divide a. O quociente de Fermat e o que sobra dessa divisao, modulo p:

    q_p(a) = (a^(p-1) - 1) / p   (mod p)

Um primo de Wieferich na base a e um p em que q_p(a) = 0: a^(p-1) - 1 e
multiplo de p^2, e nao so de p. Na base 2 so se conhecem dois, 1093 (Meissner,
1913) e 3511 (Beeger, 1922).

A conta e uma exponenciacao modulo p^2: pow(a, p - 1, p * p). O resto, menos 1,
dividido por p, da o quociente.
"""

from itertools import compress


def crivo(n):
    """bytearray com 1 nas posicoes primas de 0 a n."""
    s = bytearray([1]) * (n + 1)
    s[0] = 0
    if n >= 1:
        s[1] = 0
    i = 2
    while i * i <= n:
        if s[i]:
            s[i * i::i] = bytearray(len(range(i * i, n + 1, i)))
        i += 1
    return s


def primos(n):
    """Os primos ate n, um por vez, sem montar a lista."""
    return compress(range(n + 1), crivo(n))


def quociente(a, p):
    """q_p(a) em 0..p-1. p primo que nao divide a."""
    return (pow(a, p - 1, p * p) - 1) // p


def eh_wieferich(a, p):
    return a % p != 0 and pow(a, p - 1, p * p) == 1


def wieferich(a, n):
    """Os primos de Wieferich da base a ate n."""
    return [p for p in primos(n) if a % p and pow(a, p - 1, p * p) == 1]


def menor(a, n, lista_de_primos=None):
    """O menor primo de Wieferich da base a ate n, ou None se nao houver."""
    for p in (lista_de_primos if lista_de_primos is not None else primos(n)):
        if p > n:
            break
        if a % p and pow(a, p - 1, p * p) == 1:
            return p
    return None


def todas_as_bases(bases, n):
    """{a: [primos de Wieferich da base a ate n]}, olhando cada primo uma vez so."""
    r = {a: [] for a in bases}
    for p in primos(n):
        q = p * p
        e = p - 1
        for a in bases:
            if a % p and pow(a, e, q) == 1:
                r[a].append(p)
    return r
