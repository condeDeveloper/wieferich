"""Linha de comando.

    python -m wieferich                 base 2 ate 10^7 e o menor de cada base ate 46
    python -m wieferich 3 2000000       os primos de Wieferich da base 3 ate 2 milhoes
    python -m wieferich q 2 1093        o quociente de Fermat de 2 em 1093
"""

import sys

from . import juiz
from .medidas import menores
from .nucleo import quociente, wieferich


def resumo():
    n = 10 ** 7
    print('base 2 ate %d: %s' % (n, ', '.join(map(str, wieferich(2, n)))))
    print()
    print('o menor primo de Wieferich de cada base, ate 10^6:')
    for a, m, oeis in menores(46, 10 ** 6):
        nota = 'confere com a OEIS' if m == oeis else 'passa de 10^6 (a OEIS diz %d)' % oeis
        print('   base %2d: %-8s %s' % (a, m if m else '-', nota))


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == 'q':
        a, p = int(args[1]), int(args[2])
        print('q_%d(%d) = %d' % (p, a, quociente(a, p)))
        if p < 20000 and a == 2 and p > 2:
            print('pela soma de Eisenstein: %d' % juiz.quociente_de_2_por_eisenstein(p))
    elif len(args) == 2:
        a, n = int(args[0]), int(args[1])
        print('base %d ate %d: %s' % (a, n, ', '.join(map(str, wieferich(a, n))) or 'nenhum'))
    else:
        resumo()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
