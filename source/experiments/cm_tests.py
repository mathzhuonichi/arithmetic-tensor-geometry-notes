"""第 39 至 41 章的整数验算。只用标准库，可在优化模式运行。"""
from fractions import Fraction
from itertools import product
from math import factorial, gcd, isqrt


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def discr(a, b, c):
    """首一三次多项式的判别式。"""
    return a*a*b*b - 4*b**3 - 4*a**3*c - 27*c*c + 18*a*b*c


def modular():
    for n in (2, 4, 5, 6):
        counts = [0]*n
        for a, b, c, d in product(range(n), repeat=4):
            counts[(a*d-b*c) % n] += 1
        units = [i for i in range(n) if gcd(i, n) == 1]
        primitive = sum(gcd(a, b, n) == 1 for a, b in product(range(n), repeat=2))
        for i in units:
            check(counts[i] == primitive*n, ("基与行列式", n, i))
        if n == 5:
            check((primitive, counts[1], sum(counts[1:])) == (24, 120, 480), "五阶标记")
    for t, orbit_count in [(2, 3), (3, 6)]:
        x = Fraction(t)
        orbit = {x, 1-x, 1/x, 1/(1-x), (x-1)/x, x/(x-1)}
        j = {256*(1-z+z*z)**3/(z*z*(1-z)**2) for z in orbit}
        check(len(orbit) == orbit_count and len(j) == 1, ("勒让德族", t))
        if t == 2:
            check(j == {1728}, "正方格子")
    print("第 39 章  核对了四种级结构的基的数目、行列式纤维和勒让德族的两个参数轨道。")


def price(permutation):
    """由置换的循环数计算谱代价，结果用有理数表示。"""
    n = len(permutation)
    check(set(permutation) == set(range(n)), permutation)
    unseen, cycles = set(range(n)), 0
    while unseen:
        i = next(iter(unseen))
        cycles += 1
        while i in unseen:
            unseen.remove(i)
            i = permutation[i]
    return Fraction(3*n-cycles, 2)


def pairing():
    def multiply(p, u):
        return price([(u*j % p)-1 for j in range(1, p)])
    check(multiply(7, 11) == 8 and multiply(11, 7) == Fraction(29, 2), "七与十一")
    check(multiply(5, 2) == multiply(5, 3) == Fraction(11, 2), "模五反向")
    check(multiply(5, 1) == 4 and multiply(5, 4) == 5, "模五比较")
    for u, v in product(range(3), repeat=2):
        check(price([(j+u-v) % 3 for j in range(3)]) == (3 if u == v else 4), (u, v))
    print("第 40 章  核对了三组分支置换的循环数和三点正则作用的相对谱代价。")


def f(t):
    return t**3-t-1


def classical():
    a, b, c = 3491750, -5151296875, 12771880859375

    def h(z):
        return ((z+a)*z+b)*z+c

    def times_t(x):
        return (x[2], x[0]+x[2], x[1])

    r = (1, 0, 0)
    for k in (a, b, c):
        tr = times_t(r)
        ttr = times_t(tr)
        r = tuple(-616750*r[i]-1084125*tr[i]-820750*ttr[i]
                  + (k if i == 0 else 0) for i in range(3))
    check(r == (0, 0, 0), "H(J(T)) 除以 F(T) 的余式")
    # 下式两边次数至多四，以五点精确证恒等。
    for z in range(5):
        s, v = -a-z, b+a*z+z*z
        phi = (s**3-3*s*v-v*v+1488*s*v-162000*(s*s-2*v)
               +40773375*v+8748000000*s-157464000000000)
        check(phi == -(z+3493236)*h(z), ("二次模方程", z))
    check(discr(0, -1, -1) == -23, "约化三次多项式的判别式")
    check(discr(a, b, c) == -5**18*7**12*11**4*17**2*19**2*23, "希尔伯特类多项式的判别式")
    check(h(0) == 5**9*11**3*17**3, "H(0)")
    check(h(1728) == 7**6*11**4*19**2*23, "H(1728)")
    for p in (5, 7, 11, 17, 19):
        check(all((x*x+23) % p for x in range(p)), ("应惰性", p))
    check(all((f(x)-(x-3)*(x-10)**2) % 23 == 0 for x in range(23)), "模二十三约化")
    check(factorial(10)*5**9 < 27**9, "体积估计归纳起点")
    print("第 41 章  以整数恒等式复核两条三次方程、三条二次同源、分歧检验及体积界起点。")


def sample():
    bound = 2000
    # 4N=(2x+y)^2+23y^2，故 |y|<=sqrt(4B/23)，|x|<=sqrt(B)+|y|/2。
    ymax = isqrt(4*bound//23)
    xmax = isqrt(bound)+ymax//2+1
    norms = {x*x+x*y+6*y*y for y in range(-ymax, ymax+1)
             for x in range(-xmax, xmax+1)}
    counts = {0: 0, 1: 0, 3: 0}
    for p in range(2, bound+1):
        if p == 23 or any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        roots = [x for x in range(p) if f(x) % p == 0]
        split = any((x*x-x+6) % p == 0 for x in range(p))
        predicted = 3 if p in norms else (0 if split else 1)
        check(len(roots) == predicted, ("三次多项式的根数", p, roots, predicted))
        if p in (2, 3, 5, 59):
            check(roots == {2: [], 3: [], 5: [2], 59: [4, 13, 42]}[p], ("开篇例题", p))
        counts[len(roots)] += 1
    print(f"第 41 章  检验不超过 {bound} 且不同于 23 的 {sum(counts.values())} 个素数。"
          f"根数为零、一、三的情形分别有 {counts[0]}、{counts[1]}、{counts[3]} 例。")


if __name__ == "__main__":
    modular()
    pairing()
    classical()
    sample()
