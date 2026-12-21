"""第 27、37、42 章的圆周恒等式、误差界与有限次谱比较。仅用标准库。"""
from fractions import Fraction
from itertools import permutations, combinations
from math import sqrt, pi, log2, gcd, ceil
from cmath import exp


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def circle():
    # 比较向量值多项式在圆周上的离散平方平均与系数范数平方的加权和。
    cases = 0
    for n in range(1, 11):
        co = [[complex((i*j+2*j+1) % 5-2, (i+j*j) % 3-1) for i in range(6)] for j in range(n+1)]
        for x in (1, 1.125, 2, 4):
            samples = [x*exp(2j*pi*h/(n+1)) for h in range(n+1)]
            lhs = sum(abs(sum(z**j*co[j][i] for j in range(n+1)))**2
                      for z in samples for i in range(6))/(n+1)
            rhs = sum(x**(2*j)*abs(a)**2 for j, row in enumerate(co) for a in row)
            check(abs(lhs-rhs) <= rhs*1e-10, (x,n))
            cases += 1
    print(f'第 27 章  复向量值多项式的圆周平均恒等式共检验 {cases} 例。')
    # Y 为十六阶单位阵，C 的首个对角元为二分之一。
    rho2=(15+Fraction(1,4))/16
    e2=c=Fraction(1,64)
    check(rho2+e2+2*c==1 and c+e2==Fraction(1,32),'相关性阈值')
    out=[]
    for a in [log2(1+3/8),log2(sqrt(rho2)+4/8)/2,float(c+e2)]:
        z=1-a-1/5
        h=-sum(t*log2(t) for t in (a,z,1/5))
        out.append(ceil(16*2**(-h/z)))
    check(out==[1,3,8],'整数下界')
    print('第 27 章  同一十六阶矩阵的三种秩下界依次为 ' + '、'.join(map(str, out)) + '。')


def rank(x,y):
    # 在二元域直接消元，不借助循环数公式。
    rows=[(1<<a)^(1<<b) for a,b in zip(x,y)]
    n=len(rows)
    j=0
    for i in range(n):
        for k in range(j,n):
            if rows[k] & (1<<i):
                rows[j],rows[k]=rows[k],rows[j]
                break
        else:
            continue
        for k in range(j+1,n):
            if rows[k] & (1<<i):
                rows[k]^=rows[j]
        j+=1
    return j


def distance():
    cases=0
    for n in range(1,8):
        # 从恒等置换出发，广度优先搜索给出最少对换次数。
        e=tuple(range(n))
        dist={e:0}
        states=[e]
        for perm in states:
            for i,j in combinations(range(n),2):
                a=list(perm)
                a[i],a[j]=a[j],a[i]
                b=tuple(a)
                if b not in dist:
                    dist[b]=dist[perm]+1
                    states.append(b)
        for p in permutations(e):
            check(dist[p]==rank(e,p),p)
            cases+=1
    print(f'第 42 章  最少对换次数与二元域上的秩距离相等，共检验 {cases} 个置换。')


def actions():
    for m in (3,4,5,7,8,9,11,13,15,21,24,35,105):
        U=[x for x in range(1,m) if gcd(x,m)==1]
        n=len(U)
        A={a:tuple(U.index(a*x%m) for x in U) for a in U}
        for a in U:
            for b in U:
                r=rank(A[a],A[b])
                check((r==0)==(a==b) and (a==b or 2*r>=n),'主齐性')
        if m==5:
            check([rank(A[3],A[b]) for b in U]==[3,2,0,3], '模五单位群的秩距离向量')
    check(pow(19,-1,5)*9%5==1 and 2*3%5==11%5==1,'第 37 章的分式理想剩余类')
    check([71%p for p in [3,5,7]]==[2,1,1],'模 105 的三个分量')
    check(17**8<2*16**8 and 3*2==6,'例 42.6 的三次张量幂')
    check((4-sqrt(3))/6>3/8 and 9/4-3*log2(3)/4<9/8,'中点')
    for k,threshold in [(12,156),(5,65)]:
        n=12
        t=2
        check(k*n+k*t/2==threshold,'置换扰动下的谱阈值')
        if k==12:
            check(k*(n-5*t)>=24,'粗界')
        else:
            check(k*(3*n-14*t)>=36,'置换扰动下的中点估计')
    print('第 37、42 章  核对了分圆作用、有限次谱比较、置换扰动及中点估计。')


if __name__ == '__main__':
    circle()
    distance()
    actions()
