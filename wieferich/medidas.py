"""As medidas do README: o menor de cada base, a heuristica, a distribuicao e a soma."""

from functools import lru_cache

from . import juiz
from .nucleo import primos, quociente, todas_as_bases, wieferich


@lru_cache(maxsize=None)
def _bases(ultima, n):
    return todas_as_bases(range(2, ultima + 1), n)


def menores(ultima, n):
    """[(base, menor primo de Wieferich ate n ou None, A039951)]."""
    r = _bases(ultima, n)
    return [(a, r[a][0] if r[a] else None, juiz.A039951.get(a)) for a in range(2, ultima + 1)]


def achados(ultima, n):
    """Quantos pares (base, primo) de Wieferich ha nas bases 2..ultima ate n."""
    return sum(len(v) for v in _bases(ultima, n).values())


def previsao(ultima, n):
    """Quantos pares o acaso daria: a soma de 1/p, para cada base, nos p que nao a dividem.

    Se q_p(a) fosse um sorteio entre 0 e p - 1, cairia em 0 com chance 1/p, e a
    soma de 1/p ate n cresce como log log n: os primos de Wieferich existiriam
    sem fim, mas cada vez mais raros.
    """
    total = 0.0
    for p in primos(n):
        nao_divide = sum(1 for a in range(2, ultima + 1) if a % p)
        total += nao_divide / p
    return total


def por_faixa(ultima, n, faixas=10):
    """Os pares (base, primo) com p de 1 em 1 ordem de grandeza: {10^k: (achados, previstos)}."""
    r = _bases(ultima, n)
    limites = []
    x = 10
    while x <= n:
        limites.append(x)
        x *= 10
    out = {}
    anterior = 1
    for lim in limites:
        a = sum(1 for v in r.values() for p in v if anterior < p <= lim)
        prev = 0.0
        for p in primos(lim):
            if p > anterior:
                prev += sum(1 for b in range(2, ultima + 1) if b % p) / p
        out[lim] = (a, prev)
        anterior = lim
    return out


def distribuicao(a, n, faixas=10):
    """Em que faixa de [0, 1) cai q_p(a) / p, contando os primos ate n que nao dividem a."""
    c = [0] * faixas
    for p in primos(n):
        if a % p:
            c[quociente(a, p) * faixas // p] += 1
    return c


def qui_quadrado(contagens):
    total = sum(contagens)
    esperado = total / len(contagens)
    return sum((x - esperado) ** 2 / esperado for x in contagens)


def aditividade(n, ultima):
    """Quantas vezes q_p(ab) = q_p(a) + q_p(b) (mod p) falha, com a, b <= ultima e p <= n.

    E a regra do logaritmo: o quociente de Fermat de um produto e a soma dos
    quocientes. Devolve (testes, falhas).
    """
    testes = falhas = 0
    for p in primos(n):
        q = {a: quociente(a, p) for a in range(2, ultima * ultima + 1) if a % p}
        for a in range(2, ultima + 1):
            for b in range(a, ultima + 1):
                if a % p and b % p:
                    testes += 1
                    if q[a * b] != (q[a] + q[b]) % p:
                        falhas += 1
    return testes, falhas


def base_2(n):
    return wieferich(2, n)


def _fatores_primos(k):
    f = []
    d = 2
    while d * d <= k:
        if k % d == 0:
            f.append(d)
            while k % d == 0:
                k //= d
        d += 1
    if k > 1:
        f.append(k)
    return f


def potencias(ultima, n):
    """As potencias perfeitas a = c^k (k maximo) ate `ultima`, e o que a regra preve.

    Como q_p(c^k) = k q_p(c) (mod p), p e de Wieferich na base c^k quando p divide
    k (e nao divide c) ou quando ja era de Wieferich na base c. O menor dos dois
    e o menor da base c^k, sem conta nenhuma.

    Devolve [(a, c, k, previsto pela regra, medido)].
    """
    r = _bases(ultima, n)
    out = []
    for a in range(2, ultima + 1):
        melhor = None
        for k in range(2, a.bit_length() + 1):
            c = round(a ** (1 / k))
            for cc in (c - 1, c, c + 1):
                if cc >= 2 and cc ** k == a:
                    melhor = (cc, k)
        if melhor is None:
            continue
        c, k = melhor
        cand = [p for p in _fatores_primos(k) if c % p]
        if r.get(c):
            cand.append(r[c][0])
        out.append((a, c, k, min(cand) if cand else None, r[a][0] if r[a] else None))
    return out
