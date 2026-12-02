# wieferich

Primos de Wieferich em Python 3.10+, sem dependência nenhuma: a base 2 até 10^8, o menor de
cada base de 2 a 46, as bases de 2 a 100 até 10^6 contra a conta do acaso, e dois juízes que
não usam `pow` modular.

## O que é

Pelo pequeno teorema de Fermat, `a^(p-1) - 1` é múltiplo de `p` sempre que `p` não divide
`a`. O **quociente de Fermat** é o que sobra dessa divisão, módulo `p`:

```
q_p(a) = (a^(p-1) - 1) / p   (mod p)
```

Um **primo de Wieferich** na base `a` é um `p` com `q_p(a) = 0`: aí `a^(p-1) - 1` é múltiplo
de `p²`, e não só de `p`. Na base 2 se conhecem dois, 1093 (Meissner, 1913) e 3511 (Beeger,
1922), e ninguém sabe se há um terceiro.

A conta é uma exponenciação módulo `p²`: `pow(a, p - 1, p * p)`.

## Os quatro achados

- **Na base 2 só aparecem o 1093 e o 3511 até 10^8.** São os 5.761.455 primos até cem
  milhões, um `pow` por primo, em pouco mais de um minuto.
- **O menor de cada base bate com a OEIS de 2 a 46, fora uma.** A tabela inteira confere
  com A039951. A exceção é a base 34, cujo menor é 46.145.917.691 pela OEIS e passa do
  milhão que a busca alcança, então a tabela diz "passa de 10^6".
- **A conta do acaso acerta a soma.** Se `q_p(a)` fosse um sorteio entre 0 e `p - 1`,
  cairia em 0 com chance `1/p`. Somando `1/p` para cada base de 2 a 100 e cada primo até
  10^6 que não divide a base, o acaso previa **241,2** pares (base, primo). A busca acha
  **231**. Por faixa, a previsão erra para os dois lados (45 achados contra 59,4 previstos
  entre 11 e 100; 31 contra 22,0 entre 10^4 e 10^5), e no total fica a 4%.
- **As potências perfeitas herdam o primo sem conta nenhuma.** Como
  `q_p(c^k) = k q_p(c) (mod p)`, um primo é de Wieferich na base `c^k` quando divide `k` ou
  quando já era na base `c`. Por isso a base 8 = 2³ tem o 3, a 32 = 2⁵ tem o 5, a 4 e a 16
  ficam com o 1093 da base 2, e a 36 fica com o 66.161 da base 6. As 12 potências perfeitas
  até 100 seguem a regra, e a regra do logaritmo, `q_p(ab) = q_p(a) + q_p(b)`, não falha
  em 101.705 testes.

## O menor de cada base, até 10^6

| base | menor | | base | menor | | base | menor |
|---|---|---|---|---|---|---|---|
| 2 | 1093 | | 18 | 5 | | 33 | 2 |
| 3 | 11 | | 19 | 3 | | 34 | passa de 10^6 |
| 4 | 1093 | | 20 | 281 | | 35 | 3 |
| 5 | 2 | | 21 | 2 | | 36 | 66161 |
| 6 | 66161 | | 22 | 13 | | 37 | 2 |
| 7 | 5 | | 23 | 13 | | 38 | 17 |
| 8 | 3 | | 24 | 5 | | 39 | 8039 |
| 9 | 2 | | 25 | 2 | | 40 | 11 |
| 10 | 3 | | 26 | 3 | | 41 | 2 |
| 11 | 71 | | 27 | 11 | | 42 | 23 |
| 12 | 2693 | | 28 | 3 | | 43 | 5 |
| 13 | 2 | | 29 | 2 | | 44 | 3 |
| 14 | 29 | | 30 | 7 | | 45 | 2 |
| 15 | 29131 | | 31 | 7 | | 46 | 3 |
| 16 | 1093 | | 32 | 5 | | | |
| 17 | 2 | | | | | | |

## Bases 2 a 100: achados contra o acaso

| primos | pares achados | o acaso previa |
|---|---|---|
| 2 a 10 | 73 | 74,4 |
| 11 a 100 | 45 | 59,4 |
| 101 a 1.000 | 35 | 39,1 |
| 1.001 a 10.000 | 34 | 28,2 |
| 10.001 a 100.000 | 31 | 22,0 |
| 100.001 a 1.000.000 | 13 | 18,0 |
| total | **231** | **241,2** |

A previsão cresce como `log log n`: os primos de Wieferich seriam infinitos, mas cada vez
mais raros. De 10^5 a 10^6, nas 99 bases juntas, ela espera 18, e aparecem 13.

## O quociente parece sorteio

`q_p(2) / p` em dez faixas, para os 78.497 primos ímpares até 10^6:

| faixa | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| primos | 8.014 | 7.825 | 7.774 | 7.893 | 7.893 | 7.865 | 7.863 | 7.874 | 7.770 | 7.726 |

O qui-quadrado dá 7,61 com 9 graus de liberdade. Uma distribuição uniforme passa de 7,61 em
mais da metade das vezes, então nada aqui separa o quociente de um sorteio.

## As potências perfeitas

| base | = | a regra prevê | medido |
|---|---|---|---|
| 4 | 2² | 1093 | 1093 |
| 8 | 2³ | 3 | 3 |
| 9 | 3² | 2 | 2 |
| 16 | 2⁴ | 1093 | 1093 |
| 25 | 5² | 2 | 2 |
| 27 | 3³ | 11 | 11 |
| 32 | 2⁵ | 5 | 5 |
| 36 | 6² | 66161 | 66161 |
| 49 | 7² | 2 | 2 |
| 64 | 2⁶ | 3 | 3 |
| 81 | 3⁴ | 2 | 2 |
| 100 | 10² | 3 | 3 |

## Os dois juízes

Nenhum dos dois usa `pow(a, e, m)`.

**A potência inteira.** Calcula `a^(p-1)` como inteiro de verdade, com milhares de
algarismos, subtrai 1 e divide por `p`. É a definição crua, e confere o quociente em sete
bases para todo primo até 1.200.

**A soma de Eisenstein** (1850). Para `p` primo ímpar,

```
2 q_p(2) = 1 - 1/2 + 1/3 - ... - 1/(p-1)   (mod p)
```

com os inversos módulo `p` tirados da recorrência `inv(k) = -(p // k) inv(p % k)`, sem
exponenciação. Não aparece potência de 2 nenhuma na conta, e mesmo assim ela acha o 1093 e
o 3511. Confere `q_p(2)` para todo primo até 20.000.

## O que as medidas me corrigiram

Nada quebrou. A tabela de A039951 bateu de primeira e os dois juízes concordaram com o
`pow` desde a primeira rodada. Por isso a bateria também tem casos de cabeça, como
`q_5(2) = 3` (`2⁴ - 1 = 15 = 5 x 3`) e `q_5(3) = 1` (`3⁴ - 1 = 80 = 5 x 16`), para não
depender de um juiz que nunca discordou.

## Rodar

```bash
pip install -e ".[dev]"
pytest                              # a bateria rápida
pytest -m pesado                    # base 2 até 10^8, bases 2 a 100 até 10^6
python -m wieferich                 # base 2 até 10^7 e o menor de cada base
python -m wieferich 3 2000000       # base 3 até dois milhões
python -m wieferich q 2 1093        # um quociente de Fermat
python ferramentas/medidor.py --tudo
```

## Mapa

| arquivo | o que faz |
|---|---|
| `wieferich/nucleo.py` | crivo, quociente de Fermat, a busca numa base e em várias de uma vez |
| `wieferich/juiz.py` | potência inteira, soma de Eisenstein, a tabela da OEIS |
| `wieferich/medidas.py` | menores, achados contra o acaso, distribuição, regra do logaritmo |
| `ferramentas/medidor.py` | imprime as tabelas deste README |
| `testes/test_medidas.py` | os números acima, presos |
| `testes/test_pesados.py` | base 2 até 10^8 e as 99 bases até 10^6 |

27 testes. MIT.
