"""第 10、12 至 14、24、26 章的有限算例。只用标准库。"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import ceil, comb, exp, floor, gcd, isclose, log2, prod, sqrt


def check(statement, where):
    if not statement:
        raise ArithmeticError(where)


def rank(rows):
    pivots = {}
    for row in rows:
        row = list(map(F, row))
        for k in range(len(row)):
            if not row[k]:
                continue
            if k not in pivots:
                pivots[k] = [t / row[k] for t in row]
                break
            row = [x-row[k]*y for x, y in zip(row, pivots[k])]
    return len(pivots)


def local_spaces(shape, support):
    """逐因子计算矩阵单位作用于指定张量的结果。"""
    coords = list(product(*map(range, shape)))
    spaces = []
    for p, size in enumerate(shape):
        rows = []
        for old, new in product(range(size), repeat=2):
            rows.append([int(x[p] == new and
                             x[:p]+(old,)+x[p+1:] in support) for x in coords])
        spaces.append(rows)
    return spaces


def intersection(shape, support):
    # 三组单点变化后所得 U,V,W。映射 (U,V,W) -> (U-V,V-W) 的核识别为共同空间。
    spaces = local_spaces(shape, support)
    rows = []
    zeros = [0] * prod(shape)
    for a in spaces[0]:
        rows.append(a+zeros)
    for b in spaces[1]:
        rows.append([-x for x in b]+b)
    for c in spaces[2]:
        rows.append(zeros+[-x for x in c])
    return sum(map(rank, spaces))-rank(rows)


def rules():
    check(rank([[1, -1], [-1, 1]]) == 1 and rank([[1, 0], [0, 1]]) == 2,
          "逐坐标截断与秩")
    for shape, support, answer in [
        ((2, 2, 1), {(i, i, 0) for i in range(2)}, 1),
        ((1, 2, 2), {(0, j, j) for j in range(2)}, 1),
        ((2, 4, 2), {(i, 2*i+j, j) for i, j in product(range(2), repeat=2)}, 1),
        ((2, 2, 2), {(i, i, i) for i in range(2)}, 2),
        ((3, 4, 3), {(0, 0, 0), (1, 1, 0), (2, 2, 1), (2, 3, 2)}, 2),
    ]:
        check(intersection(shape, support) == answer, "三个空间的交的维数")
    for n in range(1, 18):
        for a, b in product(range(1, 5), repeat=2):
            terms = [comb(n, j)*a**j*b**(n-j) for j in range(n+1)]
            check(sum(terms) == (a+b)**n <= (n+1)*max(terms), "同次数合并")
    # 正方形的七种二分独立计数。
    cuts = [{k} for k in range(4)]+[{0, 1}, {0, 3}, {0, 2}]
    a = 1/sqrt(2)
    for t in [0, (1-a)/2, 1-a]:
        fees = [t]*4+[a-t]*2+[1-a-t]
        for i, j in combinations(range(4), 2):
            dist = sum(w for c, w in zip(cuts, fees) if (i in c) != (j in c))
            check(isclose(dist, sqrt(2) if j-i == 2 else 1), "方形边长")
        check(isclose(sum(fees), 1+a+t), "七种二分的权重和")
    for s in [1, 2, 3]:
        b = 2**s
        spheres = {}
        for word in product(range(b), repeat=s):
            norm = sum(x*x for x in word)
            y = 1+sum(x*(2*b)**j for j, x in enumerate(word))
            spheres.setdefault(norm, set()).add(y)
        seq = max(spheres.values(), key=len)
        check(len(seq)*(s*(b-1)**2+1) >= b**s, "球面取最大组")
        check(max(seq) <= (2*b)**s, "公差范围")
        check(all((i+j) % 2 or (i+j)//2 not in seq for i, j in combinations(seq, 2)),
              "无非平凡三项等差数列")
    check(F(3, 4)*F(4, 3) == 1 and F(3, 2)-F(4, 3) == F(1, 6), "换单位")
    print("第 10 章  核对了子空间的交、直和重数、正方形的二分权重与球面构造。")


def lagrange_coefficient_weights(degree, index):
    weights = []
    for j in range(degree+1):
        poly = [F(1)]
        for i in range(degree+1):
            if i == j:
                continue
            poly = [(a-i*b)/(j-i) for a, b in zip([0]+poly, poly+[0])]
        weights.append(poly[index])
    return weights


def rates():
    for n in range(1, 7):
        weights = lagrange_coefficient_weights(3*n, n)
        for k in range(3*n+1):
            check(sum(w*t**k for t, w in enumerate(weights)) == int(k == n),
                  "提取 n 次项的插值系数")
        # 各因子的非零坐标为 t、t²、t³，乘积中次数为 n 的项恰由各因子的一次项相乘得到。
        for powers in product([1, 2, 3], repeat=n):
            check((sum(powers) == n) == (max(powers) == 1), "三阶张量插值")
    for n in range(1, 121):
        count = sum(comb(n, j)*2**j for j in range(ceil(F(n, 8))))
        check(count < 2**n, "固定高位精度")
    for c in range(1, 7):
        for n in (10, 16, 24):
            check(2*(2*c+2)*n < 2**(n-1)*log2(exp(1)),
                  "随机选取指标的并集界")
    for entries in product([F(-53, 4), F(61, 2), F(7, 4)], repeat=3):
        h = 3+2*2+1
        a = prod(entries)*F(5, 2)
        b = prod(x % (2**h) for x in entries)*F(5, 2)
        check((a-b) % (2**3) == 0, "局部取余")
    check(F(1000)+F(1, 4) == 8*125+F(1, 4) and F(-1, 4) % 8 == F(31, 4),
          "模八余数")
    for n in range(1, 21):
        check(gcd(6**n, 10**n, 15**n) == 1, "共同次数下的最大公因数")
    for n in (1, 2, 3):
        for a, b in ((1, 2), (2, 1), (2, 3)):
            size = b**n
            M = 2**(n*n)
            fake = [[F(M)**(i-j) for j in range(size)] for i in range(size)]
            check(rank(fake) == 1, "分母无界时的秩一近似")
            check(max(v.denominator for row in fake for v in row) == M**(size-1),
                  "最大分母位数")
            for i, j in product(range(size), repeat=2):
                delta = int(i == j)-fake[i][j]
                check(delta % M == 0 or abs(delta) <= F(1, M), "两种误差")
            check(a**n*size == (a*b)**n, "张量积维数")
    print("第 14 章  核对了插值、固定精度的计数界、局部取余及分母无界时的秩一近似。")


def lifting():
    cols = ((1, -1), (1, 0), (0, -1), (1, 0))
    row = [sum(F(2)**(1-j)*col[i] for j, col in enumerate(cols)) for i in (0, 1)]
    check(row == [F(13, 4), F(-5, 2)], "带符号逐位拆分")
    # 展开四个差 Z-A 的乘积，逐项检查二进整除性。
    z = (3, -1, 4, 8)
    a = tuple(F(8*t-1, 8) for t in z)
    words = []
    for flags in product((0, 1), repeat=4):
        term = 2**12*prod(-a[j] if bit else z[j] for j, bit in enumerate(flags))
        if sum(flags) <= 1:
            check(term % 2**8 == 0, "少于两个 A 的分支")
        words.append((sum(flags), term))
    check(sum(k >= 2 for k, t in words) == 11, "剩余项数")
    check(sum(t for k, t in words) == 2**12*prod(x-y for x, y in zip(z, a)),
          "分支展开还原原式")
    n, h, delta, b, M = 1, 9, F(1, 4), 112, 1
    R = ceil(4+F(4*h, n)+4/delta)
    r = ceil(F(b, R))
    check((R, r) == (56, 2), "迭代次数与每次展开的因子数")
    check(10+20 > delta*b >= 10+18 and 337 > (M+2)*n*b and
          337-h*(r-1) >= M*n*b, "例 12.4 的递归阈值")
    for n, h, delta, b in product((1, 2, 5), (0, 2, 30), (F(1, 4), F(1, 8)), (1, 67, 165)):
        R = ceil(4+F(4*h, n)+4/delta)
        r = ceil(F(b, R))
        check(h*(r-1) <= F(n*b, 4) and R*r >= b, "取整后的位数与迭代次数")
    for b, t in product(range(1, 5), range(6)):
        count = sum(sum(row) <= t for row in product(range(t+1), repeat=b))
        check(count == comb(t+b, b), "非负多重指标计数")
    print("第 12 章  核对了逐位分解、各分支的整除性与多重指标计数。")


def reserve():
    sizes = [1, 2, 3, 3]
    cuts = [(1, 0, 1, 1), (1, 1, 0, 1), (0, 1, 1, 1)]
    for cut, expected, score in zip(cuts, (1, 1, F(1, 2)), (1, 2, 2)):
        t = max(F(r, d) for r, d in zip(cut, sizes))
        check(t == expected and F(sum(cut[:2]), 1)/t == score, "三个单点展平的归一化比值")
        check(max(270*r//d for r, d in zip(cut, sizes)) == 270*t, "四个直和块的展平秩")
    check(270+3*2 == 276 and 276+20*3 == 336 < 354 == 118*3, "辅助张量与目标张量的几何量")
    for m in range(14400, 16000):
        n = m//120
        check(118*n <= m-ceil(sqrt(m)) and 118*n <= floor(m/log2(3))*log2(3),
              "两个共享指标的截取维数")
        check(2*m < 270*n, "普通谱比较的余量")
    for q in [2, 3, 5, 7]:
        B = [[F(1) if i == j else F(-1, q) for j in range(q+1)] for i in range(q+1)]
        check(rank(B) == q and all(sum(row) == 0 for row in B), "高位数目标反例")
        check((q+1)**q >= 2*q**q, "谱损失下界")
    for p in range(2, 7):
        b, s = 4, 2
        K = (p-1)*b
        groups = {}
        for u, v in product(range(b), repeat=s):
            groups.setdefault(u*u+v*v, set()).add(K*u+v)
        seq = max(groups.values(), key=len)
        check(len(seq) >= 2, "球面上的指标数")
        for inputs in combinations_with_replacement(seq, p-1):
            for final in seq:
                exponent = sum(inputs)-(p-1)*final
                check((exponent == 0) == all(x == final for x in inputs), "均值等式的平凡解")
                check(abs(exponent) < (p-1)*K**s, "分母位数上界")
    print("第 13 章  核对了四个直和块的谱比较、位数反例及多点分母界。")


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def inner(a, b):
    return sum(x*y for left, right in zip(a, b) for x, y in zip(left, right))


def gram():
    # 两个位置之间的变号置换是两端独立变换的乘积，仍均匀。边界端口变换不改内积。
    signs = [((u, 0), (0, v)) for u, v in product((1, -1), repeat=2)]
    group = signs+[a[::-1] for a in signs]
    # C,L 各乘二，避免近似。L 的平方长度比例为 1/4。
    C, L = ((1, -1), (0, 2)), ((1, 1), (0, 0))
    words = list(product((0, 1), repeat=3))
    tally = {(u, v): 0 for u in words for v in words}
    for first, second in product(group, repeat=2):
        mats = {}
        for w in words:
            a, b, c = [(C, L)[j] for j in w]
            mats[w] = multiply(c, multiply(second, multiply(b, multiply(first, a))))
        for u, v in tally:
            tally[u, v] += inner(mats[u], mats[v])
    for (u, v), value in tally.items():
        expected = 2*3**(3-sum(u)) if u == v else 0
        check(value == 64*expected, "三个相连位置的全部交叉内积")
    # 固定一个输入时，单个限制下的交叉项可以非零。对带符号置换取平均后交叉项消失。
    c, l = ((1,), (-1,)), ((1,), (1,))
    unit = ((1,), (0,))
    moments = [inner(multiply(g, c), unit)*inner(multiply(g, l), unit) for g in group]
    check(sum(moments) == 0 and set(moments) == {-1, 1} and inner(c, l) == 0, "单例支撑的交叉项")
    print("第 24 章  核对了三个相连节点的交叉内积、全部带符号置换及单点支集情形。")


def thresholds():
    full = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    changed = [[0, -1, 1], [1, 0, 1], [1, 1, 0]]
    check(rank(full) == 3 and rank(changed) == 2, "零一目标")
    for q in range(1, 9):
        M = 2**q
        x = M+F(1, M+1)
        check(x.denominator % 2 == 1 and (1/x).denominator % 2 == 1 and
              rank([[1, 1/x], [x, 1]]) == 1, "奇分母反例")
    I = [[int(i == j) for j in range(64)] for i in range(64)]
    L = [[0]*64 for _ in range(64)]
    L[0][0] = 1
    L[1][1] = L[1][2] = F(1, 2)
    C = [[x-y for x, y in zip(r, s)] for r, s in zip(I, L)]
    check(inner(C, L) == 0 and inner(L, L) == F(3, 2), "垂直性")
    Z = [r[:] for r in C]
    Z[2][2] -= 2**12
    check(rank(Z) == 63, "实际秩")
    beta, p = F(1, 13), F(3, 128)
    for alpha, result, quoted in ((log2(1+3*sqrt(p)), 6, 2.57962), (p, 42, 5.38994)):
        z = 1-alpha-beta
        entropy = -sum(t*log2(t) for t in (alpha, beta, z))
        bound = 6-entropy/z
        check(ceil(2**bound) == result and abs(bound-quoted) < 0.000005, "对数秩下界与取整")
    # 第二行再以整数独立核实，无对数舍入。
    den = 128*13
    a, b, z = 39, 128, den-39-128
    value = 64**z * a**a * b**b * z**z
    check(41**z * den**den < value < 42**z * den**den, "整数复核保证的秩")
    print("第 26 章  核对了奇偶性、奇分母反例、矩阵秩及两种误差阈值。")


if __name__ == "__main__":
    for test in (rules, rates, lifting, reserve, gram, thresholds):
        test()
