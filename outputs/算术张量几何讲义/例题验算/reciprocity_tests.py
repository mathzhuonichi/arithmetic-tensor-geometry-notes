"""第 30 至 35、38 章的互反律与局部单位群算例。仅检验有限情形。"""
from fractions import Fraction
from itertools import combinations, product
from math import log2, prod


def check(statement, detail):
    if not statement:
        raise ValueError(detail)


def sign(n):
    return -1 if n % 2 else 1


def quadratic(a, p):
    if a % p == 0:
        return 0
    return 1 if any(x*x % p == a % p for x in range(1, p)) else -1


def cycles(images):
    check(set(images) == set(range(len(images))), images)
    remaining = set(range(len(images)))
    result = []
    while remaining:
        x = min(remaining)
        orbit = []
        while x in remaining:
            remaining.remove(x)
            orbit.append(x)
            x = images[x]
        check(x == orbit[0], images)
        result.append(tuple(orbit))
    return result


def multiplication(p, a):
    return [x*a % p for x in range(p)]


def bit_rank(columns):
    basis = {}
    for value in columns:
        while value:
            pivot = value.bit_length()
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def difference_rank(images):
    return bit_rank((1 << i) ^ (1 << j) for i, j in enumerate(images))


def integer_examples():
    primes = (3, 5, 7, 11, 13, 17, 19, 23)
    pairs = list(combinations(primes, 2))
    for p in primes:
        check(quadratic(-1, p) == sign((p-1)//2), p)
        check(quadratic(2, p) == sign((p*p-1)//8), p)
        for a in range(1, p):
            perm = multiplication(p, a)
            check(sign(difference_rank(perm)) == quadratic(a, p), (p, a))
    for p, q in pairs:
        first = sum(q*i//p for i in range(1, (p+1)//2))
        second = sum(p*i//q for i in range(1, (q+1)//2))
        check(first+second == (p-1)*(q-1)//4, (p, q))
        check((sign(first), sign(second)) ==
              (quadratic(q, p), quadratic(p, q)), (p, q))
        row = [(i*q+j) % p*q+j for i in range(p) for j in range(q)]
        col = [i*q+(i+p*j) % q for i in range(p) for j in range(q)]
        check(sign(difference_rank(row)) == sign(first), row)
        check(sign(difference_rank(col)) == sign(second), col)
    check(212**2-11 == 131*7**3, 212)
    check(all((t*t-17) % 2**k == 0 for k, t in enumerate((1, 1, 9, 9, 41), 3)), 17)
    check(cycles(multiplication(7, 11)) == [(0,), (1, 4, 2), (3, 5, 6)], 7)
    check(cycles(multiplication(11, 7)) == [(0,), (1, 7, 5, 2, 3, 10, 4, 6, 9, 8)], 11)
    print("第 30、31 章  核对了格点计数、行列置换和置换矩阵之差的秩。所用素数对共", len(pairs), "组。")


def local(a, b, p):
    if p is None:
        return -1 if max(a, b) < 0 else 1
    aa = bb = 0
    while a % p == 0:
        aa ^= 1
        a //= p
    while b % p == 0:
        bb ^= 1
        b //= p
    if p == 2:
        return sign((a-1)//2 * ((b-1)//2) + aa*((b*b-1)//8) + bb*((a*a-1)//8))
    return sign(aa*bb*((p-1)//2)) * quadratic(a, p)**bb * quadratic(b, p)**aa


def hilbert_examples():
    odd = tuple(range(1, 8, 2))
    count = 0
    for p in (2, 3, 5, 7):
        modulus = 16 if p == 2 else p*p
        units = odd if p == 2 else range(1, p)
        squares = {(t*t % modulus, t % p != 0) for t in range(modulus)}
        for u, v in product(units, repeat=2):
            for a, b in product((u, p*u), (v, p*v)):
                possible = any((xx or yy or zz) and (z-a*x-b*y) % modulus == 0
                               for (x, xx), (y, yy), (z, zz) in product(squares, repeat=3))
                check(possible == (local(a, b, p) == 1), (a, b, p))
                count += 1
    check([local(-15, -42, p) for p in (None, 2, 3, 5, 7)] == [-1, 1, -1, -1, -1], -15)
    check([local(7, 11, p) for p in (7, 11, 2, None)] == [1, -1, -1, 1], 11)
    for a, b in product(range(-20, 21), repeat=2):
        if a*b:
            check(prod(local(a, b, p) for p in (None, 2, 3, 5, 7, 11, 13, 17, 19)) == 1, (a, b))
    for n, r, delta in ((2, 1, .01), (26, 14, .001)):
        loss = (delta*(2*n+r)+3*log2(3)/32)/(1-delta)
        check(loss < .25, loss)
    check(sum(Fraction(x, 2) for x in (18, 31, 9, 8)) == 33, "总代价")
    print(f"第 32 章  核对了 {count} 组局部本原解的同余条件和 1600 组有理数的希尔伯特乘积公式。")



def function_examples():
    # 在五元域的二次扩张中，以常数项和一次项系数表示元素。
    def mul(z, w):
        a, b = z
        c, d = w
        return (a*c+3*b*d) % 5, (a*d+b*c) % 5

    def fifth(z):
        result = (1, 0)
        for _ in range(5):
            result = mul(result, z)
        return result

    for z in product(range(5), repeat=2):
        a, b = z
        check(fifth(z) == (a, -b % 5), z)
        check(mul(z, fifth(z)) == ((a*a-3*b*b) % 5, 0), z)
    check((3*4*3) % 5 == 1, "共零点")
    check((4*3*pow(2, -1, 5)) % 5 == 1, "共零点单位部分")
    check(3*pow(2, -1, 5) % 5 == 4, "共同零点的第二个因子")
    check(prod([3, 4, 3, 1]) % 5 == 1, "完整驯符号相乘")

    # 在商环 F_5[X]/(X^d-a) 中计算 X 的弗罗贝尼乌斯轨道长度。
    # 对 d 取 2、4、8 的情形，用关系 X^d=a 约化幂次。
    def orbit(d, a):
        k = 1
        for steps in range(1, d+1):
            k *= 5
            if k % d == 1 and pow(a, k//d, 5) == 1:
                return steps
        raise ValueError((d, a))

    check([orbit(4, a) for a in (1, 2, 3, 4)] == [1, 4, 4, 2], "一次闭点上方的循环长度")
    check(orbit(8, 3) == 8, "八次点")
    check(orbit(2, 3) == 2, "二次点")
    check(pow(3, 3, 5) == 2, "二十五次幂作用")

    actions = [[(i*c) % 5-1 for i in range(1, 5)] for c in range(1, 5)]
    costs2 = [[8 + bit_rank((1 << i) ^ (1 << j) for i, j in zip(first, second))
               for second in actions] for first in actions]
    check(costs2 == [[8, 11, 11, 10], [11, 8, 10, 11],
                     [11, 10, 8, 11], [10, 11, 11, 8]], "带标记置换对的谱代价的两倍")
    print("第 33 至 35 章  核对了有限域共轭、驯符号、四次覆盖、八次闭点和带标记置换对的谱代价。")


def local_field_examples():
    for j in range(6):
        check(pow(5, 2**j, 2**(j+3)) == 1+2**(j+2), (2, j))
    for p in (3, 5, 7, 11, 13):
        for j in range(4):
            check((pow(1+p, p**j, p**(j+2))-1) % p**(j+1) == 0, (p, j))
            check(pow(1+p, p**j, p**(j+2)) != 1, (p, j))
        layers = [j for j in range(1, p+1)
                  if all(pow(c, j, p) == c for c in range(1, p))]
        check(layers == [1, p], layers)
    check(all((x*x+y*y+z*z) % 4 for x, y, z in product(range(4), repeat=3)
              if x % 2 or y % 2 or z % 2), "二进模四障碍")
    print("第 38 章  核对了单位幂的赋值、分层同余条件和模四障碍。")


if __name__ == "__main__":
    integer_examples()
    hilbert_examples()
    function_examples()
    local_field_examples()
