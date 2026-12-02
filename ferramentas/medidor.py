"""Medidor: as tabelas do README em markdown.

    python ferramentas/medidor.py          ate 10^5 (bases 2 a 100) e base 2 ate 10^7
    python ferramentas/medidor.py --tudo   ate 10^6 (bases 2 a 100) e base 2 ate 10^8 (uns 3 min)
"""

import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from wieferich.medidas import (  # noqa: E402
    achados,
    aditividade,
    base_2,
    distribuicao,
    menores,
    por_faixa,
    potencias,
    previsao,
    qui_quadrado,
)


def main():
    tudo = '--tudo' in sys.argv
    t0 = time.time()
    n = 10 ** 6 if tudo else 10 ** 5

    m2 = 10 ** 8 if tudo else 10 ** 7
    t = time.time()
    print('## Base 2 ate %d: %s (%.1f s)' % (m2, ', '.join(map(str, base_2(m2))), time.time() - t))

    print()
    print('## O menor de cada base, ate %d' % n)
    print()
    print('| base | menor primo de Wieferich | A039951 |')
    print('|---|---|---|')
    for a, m, oeis in menores(46, n):
        print('| %d | %s | %s |' % (a, m if m else 'passa de %d' % n, 'confere' if m == oeis else oeis))

    print()
    print('## As potencias perfeitas ate 100 seguem a regra do logaritmo')
    print()
    print('| base | = | previsto pela regra | medido |')
    print('|---|---|---|---|')
    for a, c, k, prev, med in potencias(100, n):
        print('| %d | %d^%d | %s | %s |' % (a, c, k, prev, med))

    print()
    print('## Bases 2 a 100: achados contra o acaso, ate %d' % n)
    print()
    print('| primos | pares achados | o acaso previa |')
    print('|---|---|---|')
    anterior = 1
    for lim, (a, p) in por_faixa(100, n).items():
        print('| %d a %d | %d | %.1f |' % (anterior + 1, lim, a, p))
        anterior = lim
    print('| total | %d | %.1f |' % (achados(100, n), previsao(100, n)))

    print()
    print('## q_p(2) / p em dez faixas, primos ate %d' % n)
    print()
    d = distribuicao(2, n)
    print('| faixa | ' + ' | '.join('%d' % i for i in range(10)) + ' | qui-quadrado (9 graus) |')
    print('|---' * 12 + '|')
    print('| primos | ' + ' | '.join(map(str, d)) + ' | %.2f |' % qui_quadrado(d))

    print()
    lim = 20000 if tudo else 2000
    testes, falhas = aditividade(lim, 10)
    print('## q_p(ab) = q_p(a) + q_p(b): %d testes (a, b ate 10, p ate %d), %d falhas' % (testes, lim, falhas))

    print()
    print('medido em %.1f s' % (time.time() - t0))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
