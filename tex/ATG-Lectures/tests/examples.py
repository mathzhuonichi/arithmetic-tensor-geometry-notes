"""Exact and numerical checks for the worked examples, using only Python 3.10+."""
from fractions import Fraction
from itertools import product, permutations, combinations
from math import sqrt, log2, ceil, comb, log, exp
from collections import defaultdict
import unittest


def det(a):
    """Integer determinant by fraction-free elimination."""
    a = [list(row) for row in a]
    n, prev, sign = len(a), 1, 1
    for k in range(n - 1):
        if not a[k][k]:
            j = next((j for j in range(k + 1, n) if a[j][k]), None)
            if j is None:
                return 0
            a[k], a[j] = a[j], a[k]
            sign *= -1
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[k][k] * a[i][j] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[-1][-1]


def rank_mod(a, p):
    a = [list(row) for row in a]
    r = 0
    for col in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][col] % p), None)
        if i is None:
            continue
        a[i], a[r] = a[r], a[i]
        u = pow(a[r][col], -1, p)
        for i in range(r+1, len(a)):
            f = a[i][col] * u
            a[i] = [(v - f*w) % p for v, w in zip(a[i], a[r])]
        r += 1
    return r


def mm(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def paley(p):
    residues = {x*x % p for x in range(1, p)}
    def symbol(x):
        return 0 if x % p == 0 else 1 if x % p in residues else -1
    c = [[symbol(i-j) for j in range(p)] for i in range(p)]
    return c, [row + [1] for row in c] + [[1]*p + [0]]


def cut(support, left):
    n = len(support[0])
    basis = [sorted({tuple(t[j] for j in range(n) if (j in left) == isleft)
                     for t in support}) for isleft in (True, False)]
    a = [[0]*len(basis[1]) for _ in basis[0]]
    for t in support:
        i, k = [b.index(tuple(t[j] for j in range(n) if (j in left) == flag))
                for b, flag in zip(basis, (True, False))]
        a[i][k] = 1
    return a


class WorkedExamples(unittest.TestCase):
    def test_adelic_orthogonality(self):
        """Verify signed averaging, the row projection and the simultaneous rank bound."""
        def norm_sq(a):
            return sum(x*x for row in a for x in row)

        x = [[1, 2, 3], [1, -1, 0], [0, 1, 1]]
        y = [[-1, 2, 1], [3, 0, 1], [1, 0, 0]]
        values = []
        for perm in permutations(range(3)):
            for signs in product((-1, 1), repeat=3):
                sy = [[s*t for t in y[j]] for s, j in zip(signs, perm)]
                values.append(norm_sq(mm(x, sy)))
        self.assertEqual(3*sum(values), len(values)*norm_sq(x)*norm_sq(y))

        for a in (paley(3)[1], [[1, 2], [2, 1]]):
            n, m = len(a), norm_sq(a)//len(a)
            for i, j in permutations(range(n), 2):
                dot = sum(u*v for u, v in zip(a[i], a[j]))
                scaled = [[m*v for v in row] for row in a]
                projected = scaled.copy()
                projected[i] = [m*u-dot*v for u, v in zip(a[i], a[j])]
                self.assertEqual(det(projected), det(scaled))
                self.assertEqual(norm_sq(scaled)-norm_sq(projected), m*dot**2)
                self.assertEqual(dot == 0, n == 4)

        a, b = paley(3)[1], paley(5)[1]
        c = [[v*w for v in row for w in col] for row in a for col in b]
        self.assertEqual([rank_mod(c, p) for p in (2, 3, 5)], [24, 12, 12])
        self.assertEqual(abs(det(c)), 15**12)
        self.assertEqual(mm(c, zip(*c)), [[15*int(i == j) for j in range(24)]
                                         for i in range(24)])

    def test_reciprocity_and_supplement(self):
        primes = [p for p in range(3, 50) if all(p % i for i in range(2, p))]
        for p in primes:
            c, m = paley(p)
            n = p+1
            self.assertEqual(abs(det(m)), p**(n//2))
            self.assertEqual(rank_mod(m,p), n//2)
            self.assertEqual(rank_mod(c,p), n//2)
            self.assertEqual(mm(m,zip(*m)), [[p*int(i==j) for j in range(n)] for i in range(n)])
            pos = [[int(s == 1) for s in row] for row in c]
            eps = (-1)**((p-1)//2)
            for i,row in enumerate(mm(pos,pos)):
                for j,v in enumerate(row):
                    self.assertEqual(4*(v+pos[i][j]), (p-eps)*(1+eps*int(i==j)))
            self.assertEqual(c[2][0], (-1)**((p*p-1)//8))
            for q in primes:
                if p != q:
                    self.assertEqual(c[q%p][0]*paley(q)[0][p%q][0],
                                     (-1)**(((p-1)*(q-1))//4))
        self.assertEqual(paley(7)[0][:4], [[0,-1,-1,1,-1,1,1], [1,0,-1,-1,1,-1,1],
                                            [1,1,0,-1,-1,1,-1],[-1,1,1,0,-1,-1,1]])

    def test_remainders(self):
        residues = [(x%6,x%10,x%15) for x in range(30)]
        self.assertEqual(residues.index((5,3,8)),23)
        self.assertEqual(len(set(residues)),30)
        for p in [2,3,5,7]:
            self.assertEqual([rank_mod(cut(residues, {j}),p) for j in range(3)],[6,10,15])
        wanted = [(0,0),(0,1),(0,2),(1,0),(1,1)]
        terms = [(wanted.index((i,j)),k,k) for i,j,k in product(range(2),range(3),range(5))
                 if i == wanted[k][0] and j == wanted[k][1]]
        self.assertEqual(terms,[(i,i,i) for i in range(5)])
        for t in [1,2,3]:
            a = [[t**(3*i+j) if k==l else 0 for j,l in product(range(3),range(5))]
                 for i,k in product(range(2),range(5))]
            self.assertEqual(rank_mod(a,7),5)

    def test_staircase(self):
        for r,q in product(range(2,10), range(1,6)):
            z = [[Fraction(2)**(q*(i-j)) for j in range(r)] for i in range(r)]
            for i,j in product(range(r),repeat=2):
                self.assertEqual(z[i][j],z[i][0]*z[0][j])
            self.assertEqual(max(x.denominator for row in z for x in row), 2**((r-1)*q))
            err = sum(z[i][j]**2 for i in range(r) for j in range(i+1,r))
            self.assertLessEqual(err,Fraction(r,2**(2*q)-1))

    def test_interpolation(self):
        for n in [1,2,4,8]:
            d = 2*n+1
            weights = [(-1)**(j+1)*comb(d,j) for j in range(1,d+1)]
            for k in range(d):
                self.assertEqual(sum(v*j**k for j,v in enumerate(weights,1)),int(k==0))
        self.assertLess(3/2**(2/3),2)

    def test_copy_and_triangle(self):
        for h,v1,v2,v3,g in product(range(5),repeat=5):
            if g != h + v2 + v3 - 2*v1:
                continue
            self.assertEqual((g-h)**2,g*g-h*h-2*h*v2-2*h*v3+4*h*v1)
            if g == h:
                self.assertEqual(v2*v2+v3*v3-2*v1*v1,(v2-v1)**2+(v3-v1)**2)
        for m in [2,3,4]:
            buckets = defaultdict(list)
            for digits in product(range(m),repeat=m):
                buckets[sum(a*a for a in digits)].append(1+sum(a*(2*m)**j for j,a in enumerate(digits)))
            b = max(buckets.values(),key=len)
            self.assertFalse(any(a+c==2*d and a!=c for a,c,d in product(b,repeat=3)))
        n=24
        b={1,2,4,5}
        allowed=[(i,j,k) for i,j,k in product(range(1,n+1),repeat=3)
                 if j-i in b and k-j in b and k-i in {2*d for d in b}]
        self.assertGreaterEqual(len(allowed),len(b)*n//3)
        for i,j in combinations(range(3),2):
            self.assertEqual(len({(w[i],w[j]) for w in allowed}),len(allowed))

    def test_codes(self):
        c=[(i,j,(i+j)%3,(i+2*j)%3) for i,j in product(range(3),repeat=2)]
        for k in [1,2,3]:
            for s in combinations(range(4),k):
                a=cut(c,s)
                self.assertEqual(len(a)*len(a[0]),9*[0,3,9,3][k])
                for p in [2,3,5]:
                    self.assertEqual(rank_mod(a,p),[0,3,9,3][k])
        for a,b in product(range(-5,6),repeat=2):
            x=sorted([0,a,b,a+b])
            self.assertEqual(x[-1]+x[-2]-x[0]-x[1],abs(a+b)+abs(a-b))
        self.assertEqual(6*2*5*15,900)
        self.assertEqual(ceil(30*2**(log2(10)**2+log2(3)**2)**.5/4),97)

    def test_three_sites(self):
        # Integral perturbations of the binary diagonal by even entries.
        for z in product((-2,0,2), repeat=8):
            a,b,c,d,e,f,g,h = z
            a,h = a+1,h+1
            r,s,t = a*d-b*c, a*h+d*e-b*g-c*f, e*h-f*g
            self.assertEqual((r%2,s%2,t%2), (0,1,0))
            self.assertEqual((s*s-4*r*t)%4, 1)
        # The first slice of the ternary lift forces a nonzero minor.
        for x,y,z in product(range(-2,3),repeat=3):
            matrix = [[x,0,0],[0,y,2*x],[0,0,z]]
            minor = [[row[0], row[2]] for row in matrix[:2]]
            self.assertEqual(det(minor), 2*x*x)
        labels=[(0,j,j) for j in range(1,32)]+[(j,0,j) for j in range(1,32)]+[(j,j,0) for j in range(1,32)]
        for i in range(3):
            self.assertEqual(rank_mod(cut(labels,{i}),2),32)
        self.assertGreater(7.5-log2(31)-1.5*log2(3),.16)
        self.assertLess(5*(sqrt(3)-1.5),1.2)
        self.assertLess(log2(67/64)+1/32,.1)
        self.assertGreater(100*(.9*.16-.12),1.5*log2(3))

    def test_two_routes(self):
        e = [[0,1],[-1,0]]
        for i,j,k,l in product(range(2),repeat=4):
            self.assertEqual(int(i==k and j==l),e[i][j]*e[k][l]+int(i==l and j==k))
        c=2*sqrt(2)*(1+log2(3)/(2/3-log2(19/16)))
        self.assertLess(c,14)
        self.assertLess(1200*sqrt(2),2048-2*sqrt(14*1024))
        # The shifted construction traces the full open quarter-circle.
        for delta in (-1.9, -1, -.5, 0, .5, 1, 1.9):
            rho, sigma = sqrt(2+delta), sqrt(2-delta)
            self.assertAlmostEqual(rho**2+sigma**2, 4)
        # In the direction of (A+u,B+u), the larger surplus is negative
        # exactly when the norm is below 2n. Check the finite estimate.
        n = 1024
        h, u = sqrt(c/(2*n)), sqrt(2*c*n)
        self.assertAlmostEqual(n*h + c/(2*h), u)
        for a,b in [(1200,1200), (1024,1780), (2048,0), (0,2048)]:
            length = sqrt((a+u)**2+(b+u)**2)
            x, y = (a+u)/length, (b+u)/length
            self.assertEqual(max(a-2*n*x,b-2*n*y) >= -u, length >= 2*n)
            if length >= 2*n:
                self.assertGreaterEqual(sqrt(a*a+b*b), 2*n-2*sqrt(c*n))

    def test_box(self):
        # One label with three ports. Count the inputs at each check,
        # then verify the exact directional flux cancellations.
        for r in (1,2,4,6):
            sites=[(0,0),(1,0),(0,2)]
            tiles=set(product(range(1,r+1),repeat=3))
            def offset(o,j,s=1):
                return tuple(t+s*int(k==j) for k,t in enumerate(o))
            checks={offset(o,j) for o in tiles for j in range(3)}
            def proj(y,g):
                return sum(c*(x*g[0]+z*g[1]) for c,(x,z) in zip(y,sites))
            for g in [(2,1.5),(1,-3),(-1,-2)]:
                sums=[]
                for h in [g,tuple(-w for w in g)]:
                    k=max(range(3),key=lambda j:sum(x*y for x,y in zip(h,sites[j])))
                    incoming=[y for y in checks for j in range(3) if j!=k and offset(y,j,-1) not in tiles]
                    self.assertEqual(len(incoming),2*(len(checks)-len(tiles)))
                    sums.append(sum(proj(y,h) for y in incoming))
                dots=[sum(x*y for x,y in zip(g,xy)) for xy in sites]
                self.assertEqual(sum(sums),len(tiles)*(max(dots)-min(dots)))

    def test_truncation_and_trace(self):
        for k in range(3):
            v=sum(c*a**k for c,a in zip([Fraction(7,4), -1, Fraction(1,4)],[1,2,3]))
            self.assertEqual(v,[1,Fraction(1,2),0][k])
        self.assertEqual(2*(-16+12*2),16)
        self.assertLess(7.5+log2(93),20)

    def test_losses(self):
        for p in [3,5,7,11]:
            for scale in [.125,1,4,16]:
                self.assertLess(log(2/(1+p**(-scale))),scale*log(p)/2)
            self.assertAlmostEqual(log(2/(1+p**(-1e-6)))/1e-6,log(p)/2,places=5)

    def test_exterior(self):
        e=[[1,0,0],[0,1,0],[0,0,1]]
        for s in permutations(range(3)):
            sign=1 if s in [(0,1,2),(1,2,0),(2,0,1)] else -1
            self.assertEqual(det([e[j] for j in s]),sign)
        for n in [1,2,4,17,50]:
            for d,a,b in [(1,0,0),(.7,-.3,.7),(2,.35,2.)]:
                f=d*log(exp(a/d)+exp(b/d))
                mn=max(d*log(comb(n,k))+k*a+(n-k)*b for k in range(n+1))
                self.assertTrue(-1e-9<=n*f-mn<=d*log(n+1)+1e-9)


    def test_wedge_and_contraction(self):
        # On the graded exterior algebra check the three anticommutators.
        n=5
        def op(mask,i,create):
            if bool(mask & (1<<i))==create:
                return None
            sign=(-1)**((mask & ((1<<i)-1)).bit_count())
            return (mask ^ (1<<i),sign)
        for x,i,j in product(range(1<<n),range(n),range(n)):
            for a,b in [(True,False),(True,True),(False,False)]:
                out=defaultdict(int)
                for u,v,c,d in [(i,j,a,b),(j,i,b,a)]:
                    first=op(x,u,c)
                    if first and (last:=op(first[0],v,d)):
                        out[last[0]]+=first[1]*last[1]
                self.assertEqual({m:v for m,v in out.items() if v},
                                 {x:1} if i==j and a!=b else {})

    def test_binary_exponent_ranges(self):
        for m in [3,8,20,50]:
            for d in [1,3,6]:
                # Exponents in products of d Laurent expansions add.
                h=m**3
                s=2*d*h
                self.assertLess(d*(s+h+1),4*d*d*h)
        u=log2(31)+1.5*log2(3)
        self.assertGreater(7.5-u,.16)
        self.assertGreater(5*32**2,4*(32**2+32)+1)

    def test_simultaneous_flattening_lift(self):
        # Every binary 2x2x2 tensor, including zero. Use indices for the
        # actual field bases, then lift the three local maps and the core.
        idx=list(product(range(2),repeat=3))
        for mask in range(256):
            data={x:(mask>>j)&1 for j,x in enumerate(idx)}
            maps=[]
            core=[]
            for axis in range(3):
                cols=[tuple(data[x[:axis]+(v,)+x[axis:]] for v in range(2))
                      for x in product(range(2),repeat=2)]
                r=rank_mod(cols,2)
                if r==2:
                    maps.append([[1,0],[0,1]])
                    core.append([0,1])
                elif r==1:
                    u=next(c for c in cols if any(c))
                    maps.append([[u[0]],[u[1]]])
                    core.append([u.index(1)])
                else:
                    maps.append([[],[]])
                    core.append([])
            z={}
            for i,j,k in idx:
                v=0
                for a,b,c in product(*[range(len(x)) for x in core]):
                    v+=maps[0][i][a]*maps[1][j][b]*maps[2][k][c]*data[core[0][a],core[1][b],core[2][c]]
                z[i,j,k]=v
                self.assertEqual(v%2,data[i,j,k])
            for axis in range(3):
                fl=[[z[x[:axis]+(a,)+x[axis:]] for a in range(2)]
                    for x in product(range(2),repeat=2)]
                # All lifted entries are bits, so 3 detects the exact 2-column rank.
                self.assertEqual(rank_mod(fl,3),len(core[axis]))

    def test_parity_change_of_basis(self):
        w=[(1,0,0),(0,1,0),(0,0,1)]
        a=[[1,1],[1,0]]
        self.assertEqual(det(a),-1)
        for i,j,k in product(range(2),repeat=3):
            val=sum(a[i][x]*a[j][y]*a[k][z] for (x,y,z) in w)
            self.assertEqual(val,3-i-j-k)
            self.assertEqual(val%2,int((i+j+k)%2==0))

    def test_floor_sums(self):
        ps=[3,5,7,11,13,17,19,23,29,31]
        for p,q in permutations(ps,2):
            n=sum(q*i//p for i in range(1,(p+1)//2))
            m=sum(p*j//q for j in range(1,(q+1)//2))
            self.assertEqual(n+m,((p-1)*(q-1))//4)
            self.assertEqual((-1)**n,1 if pow(q,(p-1)//2,p)==1 else -1)
            self.assertEqual((-1)**m,1 if pow(p,(q-1)//2,q)==1 else -1)

    def test_local_forms_and_product(self):
        def remove(a,p):
            v=0
            while a%p==0:
                a//=p
                v+=1
            return v,a
        def symbol(a,b,p):
            if not p:
                return -1 if a<0 and b<0 else 1
            i,u=remove(a,p)
            j,v=remove(b,p)
            if p==2:
                return (-1)**(((u-1)//2)*((v-1)//2)
                            +i*((v*v-1)//8)+j*((u*u-1)//8))
            def ch(x):
                return 1 if pow(x,(p-1)//2,p)==1 else -1
            return (-1)**(i*j*((p-1)//2))*ch(u)**j*ch(v)**i
        values=[i for i in range(-25,26) if i]
        for a,b in product(values,values):
            result=1
            for p in [0,2,3,5,7,11,13,17,19,23]:
                result*=symbol(a,b,p)
            self.assertEqual(result,1,(a,b))
        # Independently test the 64 pairs of dyadic square classes.
        for u,v,i,j in product([1,3,5,7],[1,3,5,7],[0,1],[0,1]):
            a,b=(2**i)*u,(2**j)*v
            primitive=any((x|y|z)&1 and (z*z-a*x*x-b*y*y)%16==0
                          for x,y,z in product(range(8),repeat=3))
            self.assertEqual(primitive,symbol(a,b,2)==1,(a,b))

    def test_kummer_and_norm(self):
        # All nonzero rational points of the fourth-power cover over F_13.
        for a in range(1,13):
            mu=pow(a,3,13)
            roots={x for x in range(1,13) if pow(x,4,13)==a}
            self.assertEqual(len(roots),4 if mu==1 else 0)
        self.assertEqual([pow(x,3,13) for x in (2,3,4)],[8,1,12])
        self.assertEqual({pow(b,4,13) for b in range(1,13)},
                         {a for a in range(1,13) if pow(a,3,13)==1})
        # The full degree-two residue field for P=t^2+1 over F_3.
        def mul(z,w):
            a,b=z
            c,d=w
            return ((a*c-b*d)%3,(a*d+b*c)%3)
        self.assertEqual(mul((2,1),(2,2)),(2,0))

    def test_cyclotomic_and_level_components(self):
        self.assertEqual([(3**j)%5 for j in range(4)],[1,3,4,2])
        self.assertEqual([(2**j)%7 for j in range(3)],[1,2,4])
        self.assertEqual(sorted(x*11%5 for x in range(1,5)),list(range(1,5)))
        # The elementary factors in w(u).
        for n in (4,5,8,9,12):
            for u in range(n):
                if 1 not in {a*u%n for a in range(n)}:
                    continue
                v=pow(u,-1,n)
                h=[[1,u],[0,1]]
                k=[[1,0],[-v,1]]
                self.assertEqual([[z%n for z in row] for row in mm(mm(h,k),h)],
                                 [[0,u],[(-v)%n,0]])
        self.assertEqual({(a,3*a%8) for a in [1,3,5,7]},
                         {(1,3),(3,1),(5,7),(7,5)})

    def test_cubic_and_binary_form(self):
        def cubic(x):return x**3-x-1
        self.assertTrue(all((cubic(x)-(x-10)**2*(x-3))%23==0 for x in range(23)))
        self.assertEqual([x for x in range(59) if cubic(x)%59==0],[4,13,42])
        self.assertEqual(5*5+5*2+6*2*2,59)
        forms={x*x+x*y+6*y*y for x in range(-40,41) for y in range(-16,17)}
        for p in range(2,600):
            if p==23 or any(p%a==0 for a in range(2,int(sqrt(p))+1)):continue
            r=sum(cubic(x)%p==0 for x in range(p))
            self.assertEqual(p in forms,r==3,p)
            split=any((x*x-x+6)%p==0 for x in range(p))
            self.assertEqual(not split,r==1,p)

    def test_rank_distance_and_threshold(self):
        for n in range(2,7):
            for s in permutations(range(n)):
                cycles=0
                seen=set()
                for i in range(n):
                    if i in seen:continue
                    cycles+=1
                    j=i
                    while j not in seen:
                        seen.add(j)
                        j=s[j]
                mat=[[int(a==s[b]) for b in range(n)]for a in range(n)]
                r=rank_mod([[v-int(a==b) for b,v in enumerate(row)]
                             for a,row in enumerate(mat)],2)
                self.assertEqual(r,n-cycles)
                self.assertEqual(det(mat),(-1)**r)
        self.assertGreater((4-sqrt(3))/6,3/8)
        self.assertLess(9/4-.75*log2(3),9/8)
        self.assertLess(log2(17/16)+1/8,1/4)
        self.assertLess(log2(67/64)+1/32,.1)
        self.assertLess(10**10,32*9**9)
        for delta,lim in [(.25,11),(.1,5)]:
            h=-delta*log2(delta)-(1-delta)*log2(1-delta)
            coef=.5-delta/(1-delta)*(sqrt(3)-1)/2
            self.assertGreater(coef*ceil(lim/2),1.5*(h+delta)/(1-delta))


    def test_cm_class_polynomial(self):
        """Check the cubic, its discriminant, and the level-two identity in Chapter 43."""
        a, b, c = 3491750, -5151296875, 12771880859375

        def h(x):
            return ((x+a)*x+b)*x+c

        self.assertEqual(h(0), 5**9*11**3*17**3)
        self.assertEqual(h(1728), 7**6*11**4*19**2*23)
        self.assertEqual(a*a*b*b-4*b**3-4*a**3*c-27*c**2+18*a*b*c,
                         -5**18*7**12*11**4*17**2*19**2*23)
        for z in range(5):
            s, v = -a-z, b+a*z+z*z
            pol = (s**3+1485*s*v-v*v-162000*(s*s-2*v)+40773375*v
                   +8748000000*s-157464000000000)
            self.assertEqual(pol, -(z+3493236)*h(z))

        def horner_step(f, d):
            # Compute J(t) f + d modulo t^3 - t - 1.
            x, y, z = f
            return (-616750*x-1084125*z-820750*y+d,
                    -616750*y-1084125*(x+z)-820750*(y+z),
                    -616750*z-1084125*y-820750*(x+z))

        v = horner_step((1, 0, 0), a)
        self.assertEqual(v, (2875000, -1084125, -820750))
        v = horner_step(v, b)
        self.assertEqual(v, (1283640625, 4996468750, -4501109375))
        self.assertEqual(horner_step(v, c), (0, 0, 0))

    def test_simple_primes_of_diagonal_errors(self):
        """Check the finite certificates and the cutoff, independently of the height input."""
        self.assertEqual(1024 - 1, 3 * 11 * 31)
        self.assertGreater((Fraction(5, 3) - Fraction(1, 12))**2, Fraction(5, 2))
        self.assertGreater(2**250, (1173 * 1023)**12)
        rows = {3: ((151, 132), (331, 133)),
                11: ((89, 52), (683, 653)),
                31: ((11, 1), (311, 175))}
        for d, pairs in rows.items():
            for q, residue in pairs:
                self.assertTrue(all(q % j for j in range(2, int(sqrt(q)) + 1)))
                self.assertEqual(pow(1024, d, q*q), 1 + q * residue)
        for n in range(1, 50):
            N = 32**n
            self.assertEqual(N**3 - N, N * (1024**n - 1))
            witnesses = [3, 11, 31]
            for d, pairs in rows.items():
                if n % d == 0:
                    witnesses = [q for q, _ in pairs]
                    self.assertGreater(min(witnesses), n // d)
                    break
            bound = 1
            for q in witnesses:
                self.assertEqual((N**3 - N) % q, 0)
                self.assertNotEqual((N**3 - N) % (q*q), 0)
                self.assertNotEqual(pow(2, q-1, q*q), 1)
                bound *= q
            self.assertGreaterEqual(bound, 1023)

    def test_three_site_obstruction(self):
        """Verify the rounding margins for the three-site approximation theorem."""
        a, b = log2(67/64), 1/32
        z = 1-a-b
        s = 7.5-log2(31)-1.5*log2(3)
        entropy = -sum(t*log2(t) for t in (z, a, b))
        self.assertGreater(s, .1683)
        self.assertLess(5*(sqrt(3)-1.5), 1.1603)
        self.assertLess(a+b, .0974)
        self.assertLess(entropy, .5487)
        self.assertGreater(z*s-(a+b)*1.1603, .0388)
        self.assertLess(1.5*entropy, .8231)
        self.assertGreater(22*.0388, .8231)


if __name__ == "__main__":
    unittest.main(verbosity=2)

