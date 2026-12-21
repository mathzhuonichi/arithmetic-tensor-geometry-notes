"""第 15 至 22 章的有限算例。只用标准库，带符号置换的抽样使用固定种子。"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import atan2, comb, cos, isclose, pi, sin, sqrt
from random import Random


def check(condition, context):
    if not condition:
        raise ArithmeticError(context)


def shifted(center, index, direction):
    return center[:index] + (center[index] + direction,) + center[index + 1:]


def box(side, r, axes):
    """记录各校验端口所连接的中心，边界端口用 None 标记。"""
    cells = set(product(range(1, side + 1), repeat=r))
    reached = {shifted(o, i, 1) for o in cells for i in axes}
    checks = {}
    for y in sorted(reached):
        links = {}
        for i in axes:
            neighbor = shifted(y, i, -1)
            links[i] = neighbor if neighbor in cells else None
        checks[y] = links
    return checks


def outer(checks):
    return [(y, i) for y, ns in checks.items() for i in ns if ns[i] is None]


def raw_contraction(checks, d):
    """枚举各中心的共享指标，按边界取值统计满足所有校验式的内部解数。"""
    cells = sorted({o for ns in checks.values() for o in ns.values() if o is not None})
    rows = Counter()
    for values in product(range(d), repeat=len(cells)):
        labels = dict(zip(cells, values))
        alternatives = []
        for ns in checks.values():
            total = sum(labels[o] for o in ns.values() if o is not None)
            blank = sum(o is None for o in ns.values())
            if blank == 0:
                if total % d:
                    break
                continue
            alternatives.append([q + ((-sum(q) - total) % d,)
                                 for q in product(range(d), repeat=blank - 1)])
        else:
            for parts in product(*alternatives):
                rows[sum(parts, ())] += 1
    return rows


def sweep(checks, d, chosen, inputs, relabel=None):
    """沿指定方向消元，允许各内边两端分别施行带符号的置换。"""
    record = dict(inputs)
    tile = {}
    signs = 1
    identity = tuple(range(d))
    plus = (1,) * d
    transforms = relabel or {}

    def labels(key):
        return transforms.get(key, (identity, plus))

    # 每个中心只有一个共享指标，按选定坐标递减的顺序消元。
    for y in sorted(checks, key=lambda point: -point[chosen]):
        total = 0
        for i, o in checks[y].items():
            if i == chosen:
                continue
            if o is None:
                wire = record[y, i]
            else:
                renumber, sign = labels(("tile", o, i))
                wire = renumber.index(tile[o])
                signs *= sign[wire]
            renumber, sign = labels(("check", y, i))
            total += renumber[wire]
            signs *= sign[wire]
        renumber, sign = labels(("check", y, chosen))
        wire = renumber.index((-total) % d)
        signs *= sign[wire]
        dest = checks[y][chosen]
        if dest is None:
            record[y, chosen] = wire
        else:
            renumber, sign = labels(("tile", dest, chosen))
            tile[dest] = renumber[wire]
            signs *= sign[wire]
    return record, tile, signs


def hand_boxes():
    checks = box(2, 2, (0, 1))
    ports = outer(checks)
    rows = raw_contraction(checks, 5)
    check((len(checks), len(ports), len(rows), set(rows.values())) == (7, 6, 125, {1}),
          "四个中心的边界支集与内部解数")
    for row in rows:
        entries = dict(zip(ports, row))
        u, v, w = [entries[y, 1] for y in [(2, 1), (3, 1), (3, 2)]]
        ends = [entries[y, 0] for y in [(1, 2), (1, 3), (2, 3)]]
        check(ends == [u, -v % 5, w], row)
        for i in range(2):
            result = sweep(checks, 5, i, {k: n for k, n in entries.items() if k[1] != i})
            check(result[0] == entries, "双向消元")
    for shape, valid_picks in [((2, 2), 8), ((1, 3), 12)]:
        side, r = shape
        checks = box(side, r, tuple(range(r)))
        rows = raw_contraction(checks, 5)
        size = 3 if r == 2 else 4
        check((len(rows), set(rows.values())) == (5**size, {1}), "收缩后的支集大小与系数")
        count = 0
        for pick in combinations(range(6), size):
            subset = {tuple(q[j] for j in pick) for q in rows}
            count += len(subset) == len(rows)
        check(count == valid_picks, ("输入集数目", count))
    print("第 15 章  核对了四个中心的收缩、六个边界端口的两类支集与输入集数目。")


def eight_cells():
    checks = box(2, 3, (0, 1, 2))
    ports = outer(checks)
    check((len(checks), len(ports)) == (19, 33), "校验及边界端口计数")
    given = {k: k[1] for k in ports if k[1]}
    record, cells, sign = sweep(checks, 5, 0, given)
    check(len(given) == 22 and sign == 1, "自由输入")
    check([cells[o] for o in sorted(cells)] == [2, 2, 1, 1, 2, 2, 2, 2], cells)
    check([record[y, i] for y, i in ports if i == 0] ==
          [2, 2, 1, 2, 3, 2, 2, 2, 2, 1, 1], record)
    for i in range(3):
        selected = {k: n for k, n in record.items() if k[1] != i}
        check(sweep(checks, 5, i, selected) == (record, cells, sign), "改变消元方向")

    rng = Random(831)
    relabel = {}
    for name, keys in [("check", checks), ("tile", cells)]:
        for y in keys:
            for i in range(3):
                relabel[name, y, i] = (
                    tuple(rng.sample(range(5), 5)),
                    tuple(rng.choice((-1, 1)) for _ in range(5)))
    # 未重排时映射线性，逐个单位输入检验全部复合。施加带符号置换后另用固定样本。
    for i in range(3):
        src = [k for k in ports if k[1] != i]
        for transforms in (None, relabel):
            for basis in src:
                data = {k: int(k == basis) if transforms is None else rng.randrange(5) for k in src}
                answer = sweep(checks, 5, i, data, transforms)
                for j in range(3):
                    selected = {k: n for k, n in answer[0].items() if k[1] != j}
                    check(sweep(checks, 5, j, selected, transforms) == answer, ("有符号复算", i, j))

    by_type = [[y for y, i in ports if i == j] for j in range(3)]
    sums = [tuple(map(sum, zip(*ys))) for ys in by_type]
    check(sums == [(15, 23, 23), (23, 15, 23), (23, 23, 15)], sums)
    costs = [6 * x + 4 * y for x, y, z in sums]
    check(costs == [182, 198, 230] and costs[2] - costs[0] == 48, "两向通量")
    # 投影阈值以上有两组端口，枚举每组四个指标的所有取值。
    above = [(y, i) for y, i in ports if 6*y[0] + 4*y[1] > 23]
    check(len(above) == 8 and sum(i != 0 for y, i in above) == 6, "投影阈值")
    allowed = [(b, c, a, e) for b, c, a, e in product(range(5), repeat=4)
               if (b + c - a - e) % 5 == 0]
    check(len(allowed)**2 == 5**6, "顶层支集的基数")
    for i in range(4):
        check(len({x[:i] + x[i+1:] for x in allowed}) == 5**3, "任意三个指标唯一确定第四个指标")
    print("第 16 章  核对了八个中心的十九处校验、三个方向的消元、带符号置换及投影阈值。")


def projection(points, y):
    return tuple(sum(c * p[j] for c, p in zip(y, points)) for j in (0, 1))


def all_flux():
    # 各角区按端点对正弦、余弦精确积分，仅三角函数的浮点求值有舍入。
    points = [(3, 0), (0, 4), (0, 0)]
    marks = {0.0, 2*pi}
    for (x, y), (s, t) in combinations(points, 2):
        normal = atan2(x - s, t - y)
        marks.update((normal % (2*pi), (normal + pi) % (2*pi)))
    marks = sorted(marks)
    checks = box(2, 3, (0, 1, 2))
    integral = 0.0
    for start, stop in zip(marks, marks[1:]):
        mid = (start + stop) / 2
        best = max(range(3), key=lambda j: points[j][0]*cos(mid) + points[j][1]*sin(mid))
        for y, i in outer(checks):
            if i == best:
                continue
            x, z = projection(points, y)
            integral += (x * (sin(stop) - sin(start)) + z * (cos(start) - cos(stop))) / 4
    check(isclose(integral, 24.0, abs_tol=1e-10, rel_tol=0), ("三角形通量", integral))
    for r in range(2, 5):
        for k in range(2, r+1):
            for side in (1, 2, 3):
                for axes in combinations(range(r), k):
                    checks = box(side, r, axes)
                    n = side**r
                    extra = k*side**(r-1) - side**(r-k)
                    check(len(checks) == n + extra, (side, axes))
                    ports = outer(checks)
                    check(len(ports) == k * extra, (side, axes, "边界端口数"))
                    for vals in [(3, -2, 7, 0), (-4, 3, -6, 1), (11, 15, 9, 10)]:
                        low = min(axes, key=lambda i: vals[i])
                        high = max(axes, key=lambda i: vals[i])
                        total = sum(sum(a*b for a, b in zip(y, vals)) *
                                    (int(i != high) - int(i != low)) for y, i in ports)
                        check(total == n * (vals[high] - vals[low]), ("逐向通量", r, k, side))
    print("第 17 章  逐方向的投影恒等式成立。八个中心的边界通量除以每个端口的位数为 24。")


def ledger():
    # 第 18 章将严格误差界与等号成立的情形区分开来。
    for n in (1, 2, 3, 4):
        m, q = 2**n, 2**(n*n)
        rank_one = [[Fraction(q)**(i-j) for j in range(m)] for i in range(m)]
        for i, j in product(range(m), repeat=2):
            entry = rank_one[i][j]
            check(entry == rank_one[i][0] * rank_one[0][j], "秩一分解")
            if i < j:
                check(abs(entry) <= Fraction(1, q), "范数误差")
            elif i > j:
                check(entry.denominator == 1 and entry.numerator % q == 0, "整除误差")
            else:
                check(entry == 1, "对角")
        check(rank_one[0][-1].denominator == 2**(n*n*(m-1)), "分母指数")
        # 每项改动恰为 1/m 时，全一向量已经可能落在核中。
        check(sum(Fraction(int(j == 0)) - Fraction(1, m) for j in range(m)) == 0,
              "单位阵满秩的严格边界")
    print("第 18 章  核对了秩一近似的分母、整除性及单位矩阵的误差阈值。")


def zero_tests():
    for t in (-1, 0, 1):
        check(5 - 2*(Fraction(2)**t + Fraction(2)**(-t)) == int(t == 0), "三点插值")
    # 用拉格朗日基中 B 次项的系数独立造出范德蒙德零检验。
    for bound in (1, 2, 3, 5):
        points = range(1, 2*bound + 2)
        weights = []
        for x in points:
            poly, denom = [1], 1
            for y in points:
                if y == x:
                    continue
                denom *= x-y
                poly = [left - y*right for left, right in zip([0]+poly, poly+[0])]
            weights.append(Fraction(poly[bound]*x**bound, denom))
        for t in range(-bound, bound+1):
            check(sum(a * Fraction(x)**t for a, x in zip(weights, points)) == int(t == 0),
                  ("插值", bound, t))

    for s, m in [(2, 2), (2, 5), (3, 3), (3, 4), (4, 3)]:
        states = Counter()
        for i, g, *vs in product(range(m), repeat=s+2):
            v = vs[0]
            u = sum(vs[1:]) - (s-1)*v
            check(abs(g-i-u) <= s*(m-1), "单个坐标的指数范围")
            if g != i + u:
                continue
            a = g*g - i*i - 2*i*u
            b = sum(x*x for x in vs[1:]) - (s-1)*v*v
            valid = g == i and all(z == v for z in vs)
            check(a == (g-i)**2, "第一个平方恒等式")
            if u == 0:
                check(b == sum((z-v)**2 for z in vs[1:]), "第二个平方恒等式")
            check(2*m*a+b >= 0 and ((2*m*a+b == 0) == valid), (s, m, i, g, vs))
            states[a, b, valid] += 1
        check(states[0, 0, True] == m*m, "原指标与辅助指标独立")
        # 第二项可在两个坐标间相消，比较两个独立等式与合并等式的解集。
        for (a, b, ok), (c, d, good) in product(states, repeat=2):
            both = a+c == 0 and b+d == 0
            merged = 2*m*(a+c) + b+d == 0
            check(both == merged == (ok and good), ("两个坐标", s, m))
        if s == 2 and m == 2:
            check((1, 1, False) in states and (1, -1, False) in states, "删去第一个等式")
        if s == 3 and m == 3:
            check((0, 2, False) in states, "删去第二个等式")
    print("第 19 章  核对了范德蒙德插值、逐坐标校验、合并判据及删项反例。")


def exterior_action(move, index, state):
    if state is None:
        return None
    sign, indices = state
    insert = move == "insert"
    if insert == (index in indices):
        return None
    before = sum(1 for b in indices if b < index)
    remaining = tuple(sorted(indices + (index,))) if insert else tuple(b for b in indices if b != index)
    return sign * (-1)**before, remaining


def middle():
    for p in range(1, 8):
        for degree in range(p+1):
            for indices in combinations(range(1, p+1), degree):
                for i, j in product(range(1, p+1), repeat=2):
                    first = exterior_action("remove", j, exterior_action("insert", i, (1, indices)))
                    second = exterior_action("insert", i, exterior_action("remove", j, (1, indices)))
                    branch = defaultdict(int)
                    for term in (first, second):
                        if term is not None:
                            branch[term[1]] += term[0]
                    result = {key: x for key, x in branch.items() if x}
                    check(result == ({indices: 1} if i == j else {}), (p, i, j, indices))
                    if p == 3 and indices == (1, 3) and (i, j) == (2, 3):
                        check((first, second) == ((-1, (1, 2)), (1, (1, 2))), "外乘与内乘的符号")
    for h in range(2, 10):
        p = 2**h
        for c in range(-h, h+1):
            d = (p + 2**abs(c)) // (1+2**abs(c))
            if c < 0:
                d = p - d
            for sign in (-1, 1):
                check(Fraction(comb(p, d+sign), comb(p, d)) <= Fraction(2)**(sign*c+1),
                      ("取整损失", p, d, sign))
        for l, r in combinations(range(-h, h+1), 2):
            for t in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
                start_a = max(-l+(1-t)*r, -t*r)
                start_b = max((1-t)*r, r-t*r)
                check((1-t)*start_a + t*start_b == (1-t)*(r-l), ("区间上的加权平均", l, r, t))
    print("第 20 章  核对了外乘与内乘的反对易关系、取整损失及两分支的加权上界。")


def poles():
    normals = [(1, 0), (0, 1), (1, -1)]
    directions = [g for g in product(range(-5, 6), repeat=2)
                  if g[0] and g[1] and g[0] != g[1]]

    def dot(v, g):
        return sum(x*y for x, y in zip(v, g))

    def pole(g):
        return tuple(sum((1 if dot(g, n) > 0 else -1)*n[j] for n in normals) for j in (0, 1))

    addresses = {pole(g) for g in directions}
    check(len(addresses) == 6, "三条直线的角区")
    for g in directions:
        v = pole(g)
        check(all(w == v or dot(v, g) > dot(w, g) for w in addresses), "极点唯一")
        check(dot(v, g) >= sqrt(dot(g, g)), "极点投影")
    for h in (1, 2, 10):
        for x, dest, inc in [(0, -2, 2), (1, 2, 1), (0, 2, 2), (1, -2, 3)]:
            before = [h*v + x for v in (-2, 2)]
            after = before + [(h+1)*dest]
            check(max(after) - min(after) == 4*h + inc, "线段凸包增量")
    # 对模五零和关系的三个投影分别解码，第一因子再校正符号。
    support = [u for u in product(range(5), repeat=3) if sum(u) % 5 == 0]
    dictionaries = [{u[:j] + u[j+1:]: n for n, u in enumerate(support)} for j in range(3)]
    received = Counter()
    for n, u in enumerate(support):
        decoded = tuple(d[u[:j]+u[j+1:]] for j, d in enumerate(dictionaries))
        received[decoded] += (-1)**n * (-1)**decoded[0]
    check(received == Counter({(i, i, i): 1 for i in range(25)}), "恢复共享指标")
    print("第 21 章  核对了六个极点、线段凸包的长度增量及带符号解码。")


def loosen():
    for m in (4, 5):
        ring = [(i, (i+d) % m) for i in range(m) for d in (0, 1)]
        for colors, expected in [([i % 2 for i in range(m)], m == 4),
                                 ([0, 1, 0, 1, 2], True)]:
            views = [{(u[j], colors[u[1-j]]) for u in ring} for j in (0, 1)]
            check(all(len(view) == len(ring) for view in views) == expected, "圈图着色")
        cross = [(i, j) for i, j in product(range(m), repeat=2) if i == 0 or j == 0]
        fibres = [Counter(u[j] for u in cross) for j in (0, 1)]
        check(len(cross) == 2*m-1 and len({a for a in fibres[0].values()}) == 2, "两坐标轴的并集")
        check(not any(fibres[0][i] == fibres[1][j] == 1 for i, j in cross), "没有两个投影纤维都为单点的支集元素")
    for n in range(1, 8):
        q = 2**n
        for odd in range(-21, 22, 2):
            inverse = next(a for a in range(q) if (a*odd) % q == 1)
            for e in (0, 1, 2, n):
                factor = Fraction(inverse, 2**e)
                corrected = factor * (odd*2**e)
                check((corrected-1) % q == 0, "模逆元校正")
                check((factor * q**3) % q == 0, "校正后整除误差的整除性")
                check(abs(factor / q**3) <= Fraction(1, q), "校正后的范数误差界")
    check(Fraction(11, 4)*12 == 33, "权重乘积")
    print("第 22 章  核对了支集投影的反例、圈图着色及带权对角张量的系数校正。")


if __name__ == "__main__":
    for run in (hand_boxes, eight_cells, all_flux, ledger, zero_tests, middle, poles, loosen):
        run()
