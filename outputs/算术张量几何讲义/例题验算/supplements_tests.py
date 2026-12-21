"""《算术张量几何讲义》第 42 章和附录 B、C 的有限算例。仅用标准库。"""

from fractions import Fraction
from itertools import permutations, product
from math import comb, gcd


def check(condition, context):
    if not condition:
        raise ArithmeticError(context)


def separation():
    """用整数比较谱上界，并为三种单点展平各选取一个单位子矩阵。"""
    d = 25
    check(all(27*(j-1)**2 >= j**3 for j in range(2, d)), "更小维数的上界")
    check(27*(d-1)**2 == 15552 < 15625 == d**3, "命题 B.2 的严格分离")
    diagonal = {(i, i, i) for i in range(d)}
    other = {x for j in range(1, d) for x in ((0, j, j), (j, 0, j), (j, j, 0))}
    for support in (diagonal, other):
        for axis in range(3):
            rows = [set() for _ in range(d)]
            for x in support:
                rows[x[axis]].add(x[:axis] + x[axis+1:])
            check(all(rows) and len(set().union(*rows)) == len(support), "引理 B.1 的行支集")
            columns = [min(row) for row in rows]
            check(all((col in row) == (i == j) for i, row in enumerate(rows)
                      for j, col in enumerate(columns)), ("单位子矩阵", axis))
    print("附录 B  谱上界首次严格分离的维数为 25，六个单点展平均含 25 阶单位子矩阵。")


def subsets(initial):
    mask = initial
    while mask:
        yield mask
        mask = (mask-1) & initial
    yield 0


def direct(x, y):
    """直接展开平方自由单项式的乘积，舍去含重复变量的项。"""
    z = [0]*len(x)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            if not i & j:
                z[i | j] ^= a*b
    return z


def convolution(m, x, y):
    """按引理 C.3 对子集大小分层。在二元域上容斥符号均为一。"""
    size = 1 << m
    counts = [bin(u).count("1") for u in range(size)]
    terms = [[0]*(m+1) for _ in range(size)]
    operations = 0
    for u in range(size):
        a, b = [0]*(m+1), [0]*(m+1)
        for v in subsets(u):
            a[counts[v]] ^= x[v]
            b[counts[v]] ^= y[v]
        for i in range(m+1):
            for j in range(m+1-i):
                terms[u][i+j] ^= a[i]*b[j]
                operations += 1
    check(operations == size*comb(m+2, 2), ("定理 C.4 的乘法次数", m))
    return [sum(terms[u][counts[s]] for u in subsets(s)) % 2 for s in range(size)]


def subset_examples():
    for m in range(1, 6):
        size = 1 << m
        # 前四种规模逐对核对全部基向量。另对稠密输入检查模二抵消。
        basis = [[int(i == j) for i in range(size)] for j in range(size)] if m <= 4 else []
        samples = [[(i*i+j*i+j) % 7 < 4 for i in range(size)] for j in range(7)]
        for x, y in product(basis + samples, repeat=2):
            check(convolution(m, x, y) == direct(x, y), ("子集卷积", m, x, y))
    print("附录 C  一至五个变量的分层子集卷积与直接乘法一致，乘法次数符合定理 C.4。")


def rank_distance(sigma, tau):
    """用二元域列消元计算两个置换矩阵之差的秩。"""
    pivots = {}
    for a, b in zip(sigma, tau):
        col = (1 << a) ^ (1 << b)
        while col:
            j = col.bit_length()
            if j not in pivots:
                pivots[j] = col
                break
            col ^= pivots[j]
    return len(pivots)


def relative_cycles(sigma, tau):
    inverse = {v: i for i, v in enumerate(tau)}
    remaining = set(sigma)
    lengths = []
    while remaining:
        x = min(remaining)
        length = 0
        while x in remaining:
            remaining.remove(x)
            x = inverse[sigma[x]]
            length += 1
        lengths.append(length)
    return lengths


def unit_actions(m):
    units = [a for a in range(m) if gcd(a, m) == 1]
    return {a: tuple(units.index(a*x % m) for x in units) for a in units}


def distances():
    for n in range(1, 6):
        for s, t in product(permutations(range(n)), repeat=2):
            check(rank_distance(s, t) == n-len(relative_cycles(s, t)), ("命题 42.1", s, t))
    for m in (3, 5, 7, 13, 105):
        actions = unit_actions(m)
        n = len(actions)
        for g, h in product(actions, repeat=2):
            relative = g*pow(h, -1, m) % m
            order = next(i for i in range(1, n+1) if pow(relative, i, m) == 1)
            r = rank_distance(actions[g], actions[h])
            check(order*r == n*(order-1), ("命题 42.2", m, g, h))
    a = unit_actions(5)
    n, k = len(a), 3
    r = rank_distance(a[3], a[2])
    check(relative_cycles(a[3], a[2]) == [2, 2] and r == 2, "例 42.6 的相对置换")
    b, q, e = 1, 7, Fraction(1, 48)
    check((1+3*e)**8 < 2 and Fraction(b, b+q) == Fraction(1, 8), "误差参数")
    check(k*n+Fraction(3*k*r, 8)-Fraction(9, 4) == 12, "严格下界的右端")
    check(k*n+Fraction(k*r, 2) == 15 and k*n == 12, "精确目标的谱值")
    pi = (3, 1, 2, 0)
    check(rank_distance(pi, a[1]) == rank_distance(pi, a[4]) == 1, "扰动边界的非唯一性")
    n, t = len(unit_actions(13)), 2
    check(4*(3*n-14*t) < 36 <= 5*(3*n-14*t), "命题 42.8 的中点估计")
    check(11*(n-5*t) < 24 <= 12*(n-5*t), "原估计的充分条件")
    print("第 42 章  核对了五元集以内的全部置换对、五个单位群的正则作用及有限次谱判据的常数。")


if __name__ == "__main__":
    separation()
    subset_examples()
    distances()
