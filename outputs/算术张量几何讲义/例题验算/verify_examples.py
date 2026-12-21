#!/usr/bin/env python3
"""《算术张量几何讲义》例题验算。运行 python3 verify_examples.py。

只用 Python 3.8 及以上的标准库。整数与分数作精确检查，投影积分用中点法。
本脚本核对有限例题及其常数，不检验文献中的谱存在性、稳定性或渐近定理。
"""
from fractions import Fraction as Q
from itertools import product
from math import cos, dist, log2, pi, sin, sqrt


def check(ok, name):
    if not ok:
        raise AssertionError(name)


def ranks(table, group=False):
    """由零一张量的支集计算各非平凡二分的展平秩。掩码最低位代表 A。"""
    k = len(table[0])
    result = {}
    for mask in range(1, (1 << k) - 1):
        rows = {}
        for entry in table:
            left = tuple(x for i, x in enumerate(entry) if mask >> i & 1)
            right = tuple(x for i, x in enumerate(entry) if not (mask >> i & 1))
            rows.setdefault(left, set()).add(right)

        # 本例中，不同的非空行支集两两不交。对每类行各选一行及支集内一列，
        # 所得子矩阵为单位阵，故秩等于非空支集种数，非零 Smith 不变因子全为一。
        blocks = {frozenset(s) for s in rows.values()}
        cols = set().union(*blocks)
        check(sum(map(len, blocks)) == len(cols), "存在相交而不同的行支集")
        result[mask] = len(blocks)
        if group:
            check(len(rows) * len(cols) == len(table) * len(blocks), "群码投影公式")
    return result


def integrate(points, weights, steps=16384):
    """沿每个方向按投影坐标排序。相邻投影间隙内，切割及其权重固定。"""
    total = 0.0
    for j in range(steps):
        angle = pi * (j + 0.5) / steps
        c, s = cos(angle), sin(angle)
        proj = sorted((x*c + y*s, i) for i, (x, y) in enumerate(points))
        mask = 0
        for (u, i), (v, _) in zip(proj, proj[1:]):
            mask |= 1 << i
            total += (v-u) * weights[mask]
    return total * pi / (2*steps)


def triangle():
    same = [(j, j, j) for j in range(2)]
    edges = [((i, k), (i, j), (j, k)) for i, j, k in product(range(2), repeat=3)]
    check(ranks([(i, 0, i) for i in range(2)])[2] == 1, "第二因子的一维展平")
    # AB=9，AC=8，BC=7
    abc = [(0, 0), (9, 0), (16/3, sqrt(64-(16/3)**2))]
    t = [integrate(abc, {m: m in (b, 7-b) for m in range(1, 7)}) for b in (1, 2, 4)]
    check(max(abs(x-y) for x, y in zip(t, (5, 4, 3))) < 1e-6, "切线长")
    for table, cost in ((same, 12), (edges, 24)):
        value = integrate(abc, {m: log2(r) for m, r in ranks(table).items()})
        check(abs(value-cost) < 1e-6, "三角形投影平均")
    print("第 1、2 章  投影积分给出的切线长约为 5、4、3，两个张量的积分值约为 12、24。")


def ruler():
    u = [(i, i, 0) for i in range(4)]
    v = [(0, i, i) for i in range(4)]
    both = [tuple((color, x) for x in row) for color, tab in enumerate((u, v)) for row in tab]
    for tab, pair in ((u, (4, 1)), (v, (1, 4)), (both, (5, 5))):
        r = ranks(tab)
        check((r[1], r[4]) == pair, "直和的两个单点展平")
    check(5**2 > 2**4, "投影积分与直和可加性不相容")
    d = 32
    y = [(j, j, j) for j in range(d)]
    other = [row for j in range(1, d) for row in ((0, j, j), (j, 0, j), (j, j, 0))]
    check(ranks(y) == ranks(other) == dict.fromkeys(range(1, 7), d), "展平的最大阶非零子式")
    check(27*(d-1)**2 < d**3, "谱上界的严格间隙")
    print("第 3 章及附录 B  直和的两个指定展平的秩均为 5。维数为 32 时，两个张量的各展平均含 32 阶单位子矩阵。")


def seats():
    # 枚举七种无序二分，取 A 所在的一侧为代表，每个点对应一个二进位。
    for mask in range(1, 15, 2):
        def cut(indices):
            bits = mask & indices
            return int(0 < bits < indices)

        ad, bc = cut(0b1001), cut(0b0110)
        abc, bcd, all_four = cut(0b0111), cut(0b1110), cut(0b1111)
        check(all_four+ad*bc == ad+abc+bcd-all_four, "四点公式的二分恒等式")
    print("第 4 章  四点公式在七种二分下均成立。")
    for d in (2, 3, 4, 5, 6):
        table = [(i, j, (i+j) % d, i) for i, j in product(range(d), repeat=2)]
        r = ranks(table, group=True)
        check(set(ranks([row[:3] for row in table]).values()) == {d}, "三阶加法张量")
        for m, n in r.items():
            split = ((m & 1) != (m >> 3 & 1)) and ((m >> 1 & 1) != (m >> 2 & 1))
            check(n == (d*d if split else d), "四阶群码张量")

    # 直接对各展平秩的对数积分，结果除以 log₂ d。
    w = {m: log2(n)/log2(r[1]) for m, n in r.items()}
    a, b, c, corner = (0, 0), (1, 0), (1, 1), (0, 1)
    parallel = integrate([a, b, c, corner], w)
    diagonal = integrate([a, b, corner, c], w)
    check(abs(parallel-(1+sqrt(2))) < 1e-6, "平行边配置")
    check(abs(diagonal-2*sqrt(2)) < 1e-6, "对角线配置")
    print(f"第 4 章  平行边与对角线配置下的归一化积分分别约为 {parallel:.8f}、{diagonal:.8f}。")
    # 按附录 B 的方向将 D 从 A 移至 C，端点重合时相应投影间隙为零。
    path = []
    for j in range(5):
        seat = (j/4, j/4)
        value = integrate([a, b, c, seat], w)
        predicted = 1+1/sqrt(2) + (dist(a, seat)+dist(b, seat)-dist(a, b))/2
        check(abs(value-predicted) < 1e-6, "附录 B 的三角形 ABD 切线长公式")
        path.append(value)
    check(all(x < y for x, y in zip(path, path[1:])), "五个位置的积分值严格递增")
    check(abs(path[0]-(1+1/sqrt(2))) < 1e-6, "端点 A 的三阶群码张量")
    print("附录 B  点 D 从 A 移至 C 时，五个等距位置的归一化积分依次约为", "、".join(f"{x:.6f}" for x in path) + "。")


def two_errors():
    for q in (1, 2, 8, 20):
        m = 2**q
        z, g, err = (1, Q(1, m), m, 1), (0, 0, -m, 0), (0, -Q(1, m), 0, 0)
        check(z[0]*z[3] == z[1]*z[2] and z[0] != 0, "秩一近似矩阵")
        check(tuple(map(sum, zip(z, g, err))) == (1, 0, 0, 1), "两种误差的符号")
    # 1+1/√15 < 4/3，且 (4/3)^5 < 2^4，故对数小于 4/5。
    check(15 > 3**2 and Q(4, 3)**5 < 2**4 and Q(15, 9)*(8-Q(4, 5)) == 12,
          "十六阶单位矩阵的近似秩下界")
    bound = 15/9 * (8-log2(1+1/sqrt(15)))
    print(f"第 5 章  十六阶单位矩阵的近似秩下界约为 {bound:.6f}，秩至少为 13。")
    trace, approx = 2*(-16), -32-Q(15, 16)
    rem = trace-1-approx
    check(trace % 32 == 0 and rem == -Q(1, 16) and -approx+trace-rem == 1, "二次域迹")
    print("第 6 章  迹为 −32，余项为 −1/16，反推目标值为 1。")


def lookup():
    e = ((0, 1), (-1, 0))
    for i, j, k, l in product(range(2), repeat=4):
        check(e[i][j]*e[k][l] + (i == l)*(j == k) == (i == k)*(j == l), "二阶反对称张量的收缩恒等式")
    # log₂(19/16)<1/4，log₂ 3<8/5。以有理数上界先精确检验 C<14。
    check(Q(19, 16)**4 < 2 and 3**5 < 2**8, "对数上界")
    check(8*(1+Q(8, 5)/Q(5, 12))**2 < 14**2, "常数 C 的平方")
    # √(14·1024)<120，保守地将右端减去 100，仍然大于 1200√2。
    check(14*1024 < 120**2 and (2048-2*120-100)**2 > 2*1200**2, "有限维间隙")
    theta = 2/3-log2(19/16)
    c = 2*sqrt(2)*(1+log2(3)/theta)
    gap = 2048-2*sqrt(14*1024)-1200*sqrt(2)
    print(f"第 7 章  收缩恒等式的 16 个坐标均相符。常数 C 约为 {c:.6f}，用 14 代入的间隙约为 {gap:.6f}。")


def arithmetic():
    # 变号使首行、首列全为 1。其余九项的 512 种取值覆盖全部行列式绝对值。
    determinants = set()
    for a, b, c, d, e, f, g, h, i in product((0, -2), repeat=9):
        determinants.add(abs(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)))
    check(determinants == {0, 8, 16}, "四阶符号矩阵")
    check(Q(2, 1)/(1+Q(1, 4)) * 2/(1+Q(1, 3)) == Q(12, 5), "矩阵 T 的总损失")

    def once(n):
        p, value = 2, 1
        while p <= n:
            count = 0
            while n % p == 0:
                count += 1
                n //= p
            if count == 1:
                value *= p
            p += 1
        return value

    check(once(8**3-8) == 7 and once(9**3-9) == 5, "三个连续整数")
    check(once(8)*once(9)*once(10) == 10, "分别计算再相乘")
    print("第 8 章  四阶符号矩阵行列式的绝对值只有 0、8、16。P(504)=7，P(720)=5。")


def several_groups():
    # 改变组数与指标重数，逐一核对每个二分的展平秩公式。
    for d in (2,3,5,7):
        for m in range(3,min(6,d+1)+1):
            cols = [0,0,1,1]+list(range(2,m))
            def record(i,j):
                return tuple(j if a==0 else (i+(a-1)*j)%d for a in cols)
            data=[record(i,j) for i,j in product(range(d),repeat=2)]
            for mask,r in ranks(data,True).items():
                seen=lambda a:len({(mask>>k)&1 for k,x in enumerate(cols) if x!=a})==2
                q=sum(seen(a) for a in range(m))-(m-2)
                check(r==d**q,"分组群码的展平秩公式")
    print("第 4 章  分组群码的展平秩公式在各二分下均成立，模数为 2、3、5、7。")


def residues():
    check(sum(x*y for x,y in zip((70,21,15),(2,3,2)))%105==23,"孙子算经")
    check(len({(x%3,x%5,x%7) for x in range(105)})==105, "余数双射")
    for moduli, size, digits in [
            ((6,10,15),30,[(2,1),(3,1),(5,1)]),
            ((4,6,12),12,[(2,1),(2,2),(3,1)])]:
        data={(x,)+tuple(x%j for j in moduli) for x in range(size)}
        check(len(data)==size, "余数表行数")
        def pieces(x,mod):
            return tuple((x//(p**(a-1)))%p for p,a in digits if mod%(p**a)==0)
        encoded={tuple(pieces(x,m) for x,m in zip(row,(size,)+moduli)) for row in data}
        expected={tuple(tuple(k for k,(p,a) in zip(c,digits) if m%p**a==0)
                        for m in (size,)+moduli)
                  for c in product(*(range(p) for p,a in digits))}
        check(encoded==expected, "独立共享指标的坐标重排")
        if size==30:
            check((23,5,3,8) in data, "余数例")
            rs=ranks(list(data), True)
            check(rs[3]==rs[6]==30, "两个展平秩给出的下界")
            out=[]
            for (a,b),aa,c,(bb,cc) in product(product(range(2),range(3)),range(2),range(5),
                                               product(range(3),range(5))):
                if a==aa and b==bb and c==cc:
                    out.append(((a,b,c),(a,b),(a,c),(b,c)))
            check(set(out)==encoded and len(out)==30 and 6*2*5*15==30**2, "四边方案")
    check(77**2+36**2==85**2 and 30**85*10**77*3**36>384**85, "菱形整数估计")
    check(332<30**(1+1/sqrt(2))<333, "正方形估计")
    print("导论及第 6 章  余数关系分解为独立共享指标。四条边的维数积为 900，菱形估计给出的两项和下界为 97。")


def binary_changes():
    """枚举三个因子上的可逆矩阵。用非零坐标表示指示张量。"""
    triples = list(product(range(2), repeat=3))
    same = [(0, 0, 0), (1, 1, 1)]
    add = [(i, j, (i+j) % 2) for i, j in product(range(2), repeat=2)]
    w = [(0, 0, 1), (0, 1, 0), (1, 0, 0)]

    def change(table, matrices):
        a, b, c = matrices
        return tuple(sum(a[i][x]*b[j][y]*c[k][z] for x, y, z in table)
                     for i, j, k in triples)

    def indicator(table):
        return tuple(int(t in table) for t in triples)

    def reduce_two(values):
        return tuple(x % 2 for x in values)

    gl = [((a, b), (c, d)) for a, b, c, d in product(range(2), repeat=4)
          if (a*d-b*c) % 2]
    choices = list(product(gl, repeat=3))
    check(len(gl) == 6 and len(choices) == 216, "模二可逆换基总数")
    for bases in choices:
        check(reduce_two(change(same, bases)) != indicator(add), "模二对角张量到加法张量的局部换基")
        check(reduce_two(change(add, bases)) != indicator(same), "模二加法张量到对角张量的局部换基")
    print("第 4 章  穷举 216 种局部换基，模二加法张量与对角张量不等价。")
    ell = ((1, 1), (1, 0))
    check(ell in gl and reduce_two(change(w, (ell,)*3)) == indicator(add),
          "张量 W 经模二换基后的八个坐标")
    print("第 4 章  在三个因子上分别施加 L，张量 W 模二约化后得到二元加法张量。")
    f = ((1, 1), (1, -1))
    check(change(add, (f,)*3) == tuple(4*x for x in indicator(same)), "加法张量的傅里叶变换")
    check(change(same, (f,)*3) == tuple(2*x for x in indicator(add)), "对角张量的傅里叶变换")
    print("第 11 章  整系数傅里叶变换将两个张量分别映为对方的 4 倍与 2 倍。")


def precision_thresholds():
    """核对两个误差阈值、熵及 256 阶算例。"""
    def entropy(ps):
        return -sum(p*log2(p) for p in ps if p)

    # 只储存非零项，行列从一开始。余下 254 阶是单位块。
    y = {(i, i): 1 for i in range(1, 257)}
    z = dict(y)
    z[1, 2], z[2, 1] = -4, -Q(1, 2)
    g, tail = {(1, 2): 4}, {(2, 1): Q(1, 2)}
    check(all(y.get(t, 0) == z.get(t, 0)+g.get(t, 0)+tail.get(t, 0)
              for t in y.keys() | z.keys() | g.keys() | tail.keys()), "256 阶矩阵的双误差分解")
    check(z[1, 1]*z[2, 2]-z[1, 2]*z[2, 1] == -1, "左上角二阶块可逆")
    b, q = 1, 2
    check(all((2**b*x) % 1 == 0 for x in z.values()) and all(x % 2**q == 0 for x in g.values()),
          "半整数条件与模四整除性")
    eps2 = sum(x*x for x in tail.values()) / sum(x*x for x in y.values())
    check(eps2 == Q(1, 32)**2, "相对误差的平方")
    alpha, beta = log2(1+3*sqrt(eps2)), Q(b, b+q)
    theta = 1-alpha-beta
    h = entropy((theta, alpha, beta))
    lower = log2(len(y))-h/theta
    check([round(x, 5) for x in (alpha, theta, h, lower)] ==
          [0.12928, 0.53738, 1.39137, 5.41085], "两个误差阈值、熵和对数秩下界")
    check(log2(42) < lower < log2(43), "秩的整数下界")
    print(f"第 6 章  256 阶矩阵例中的熵约为 {h:.5f}，对数秩至少约为 {lower:.5f}，秩至少 43，实际为 256。")

    # 当 b=1、q=2 时，正余量等价于 (1+3ε)^3 < 4。以 1/256 为步长检验此条件。
    usable = [i for i in range(65) if (1+3*Q(i, 256))**3 < 4]
    check(usable == list(range(51)), "相对误差的离散阈值")
    check([q*j-b*(12-j) for j in (4, 5)] == [0, 3], "十二次张量幂的整除余量")
    print("第 6 章  相对误差从 50/256 增至 51/256 时余量变负。十二次幂中含四个或五个整除误差因子时，整除余量分别为 0、3。")
    words = sum(word.count("Z") == 3 and word.count("L") == 2
                for word in product("ZLG", repeat=6))
    bits = 6*entropy((Q(3, 6), Q(2, 6), Q(1, 6)))
    check(words == 60 and log2(words) < bits and round(bits, 2) == 8.75, "六次幂中的排列数上界")
    print(f"第 6 章  三个主项、两个范数误差项和一个整除误差项共有 {words} 种排列，排列数的对数上界约为 {bits:.2f} 位。")


def three_port_box():
    """把每个未知数写成 22 个输入的线性组合，一次校验全部输入的系数。"""
    from itertools import permutations

    def step(point, leg, offset):
        return tuple(v+offset if i == leg else v for i, v in enumerate(point))

    cells = set(product((1, 2), repeat=3))
    sites = {step(o, leg, 1) for o in cells for leg in range(3)}
    # 同一中心的三个内部端口共享指标。边界端口由校验位置与方向标记。
    ports = {}
    for y in sites:
        row = []
        for leg in range(3):
            o = step(y, leg, -1)
            row.append(o if o in cells else (y, leg))
        ports[y] = row
    check(len(cells) == 8 and len(sites) == 19, "三维格点网络的校验位置")
    check(ports[2, 2, 2] == [(1, 2, 2), (2, 1, 2), (2, 2, 1)], "内部校验节点的三个相邻中心")
    check((-2-2) % 5 == 1 and (-1-2) % 5 == 2, "模五校验的正算和反算")
    incoming_weights = {}
    for order in permutations(range(3)):
        first, second, third = order
        inputs = sorted(p for row in ports.values() for i, p in enumerate(row)
                        if i != first and p not in cells)
        outputs = {row[first] for row in ports.values() if row[first] not in cells}
        n = len(inputs)
        check(n == len(set(inputs)) == 22 and len(outputs) == 11, "边界端口数量")
        check(set(inputs).isdisjoint(outputs), "输入和输出必须分开")
        # 三点投影取 2、0、−2，反序恰好给出反向投影。并列的校验互不依赖。
        def projection(y):
            return 2*y[first]-2*y[third]

        values = {p: tuple(int(i == j) for j in range(n)) for i, p in enumerate(inputs)}
        for y in sorted(sites, key=projection, reverse=True):
            target, left, right = (ports[y][i] for i in order)
            check(left in values and right in values and target not in values,
                  "每次消元前恰有两个端口的指标已知")
            values[target] = tuple((-a-b) % 5 for a, b in zip(values[left], values[right]))
        check(set(values) == cells | set(inputs) | outputs, "内部和输出全部唯一确定")
        for row in ports.values():
            check(all(sum(column) % 5 == 0 for column in zip(*(values[p] for p in row))),
                  "每个校验式对所有模五输入均成立")
        # 按边长二缩放位置，暂略公因子 log₂ 5。
        incoming_weights[order] = Q(sum(projection(y) for y, leg in inputs), 2)
    check(len(incoming_weights) == 6, "三点严格投影次序")
    print("第 16 章  网络含 8 个中心、19 个校验节点。六种投影次序各有 22 个输入、11 个输出，模五下每组输入恰有一解。")
    check(all(weight+incoming_weights[order[::-1]] == len(cells)*Q(2-(-2), 2)
              for order, weight in incoming_weights.items()), "正反方向的边界通量")
    print("第 17 章  三点投影为 2、0、−2 时，正反方向的输入位置投影和为 16，等于八个中心缩放后的投影宽度之和。")


def transfer_examples():
    def det(m):
        a, b, c, d = m
        return a*d-b*c

    # 每个二次域元素用有理部分和根号二的系数表示。
    a, b = -16, 12
    check((a+2*b, a+b) == (8, -4) and 2*(a+2*b) == 16, "乘以一加根号二再求迹")
    check((1-a)**2-2*b**2 == 1, "一减乘子所得元素的域范数")
    print("第 28 章  二次域中乘积的迹为 16，一减乘子所得元素的范数为 1。")
    x = Q(3, 8)
    m = (1, x, x, x*x)
    rounded = tuple(Q(round(2*v), 2) for v in m)
    check(det(m) == 0 and det(rounded) == -Q(1, 4), "逐坐标舍入会改变秩")
    weights = (Q(7, 4), -1, Q(1, 4))
    samples = [(1, y, y, y*y) for y in (1, 2, 3)]
    restored = tuple(sum(w*v for w, v in zip(weights, col)) for col in zip(*samples))
    check(all(det(sample) == 0 for sample in samples) and restored == rounded,
          "由三个秩一矩阵插值恢复舍入结果")
    print("第 28 章  逐坐标舍入使秩从一增至二。三个秩一矩阵的线性组合精确恢复舍入结果。")


if __name__ == "__main__":
    residues()
    triangle()
    ruler()
    seats()
    several_groups()
    two_errors()
    lookup()
    arithmetic()
    binary_changes()
    precision_thresholds()
    three_port_box()
    transfer_examples()
    print("有限例题验算完成。积分采用数值抽查，不据此判定研究手稿中的定理。")

