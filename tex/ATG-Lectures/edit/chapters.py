# Chapter keys, components in reading order and names.
ORDER="""crt addition minor spectrum metric plane codes
modular lifting terminal precision
lattice elimination flux boundary interpolation decode fibres extension random comparison
applications crossing variants circle
trace smith adelic residue exterior
gauss signs hilbert places weiltame cover cyclo classfield kw
modularcurve weil complex actions""".split()
PARTS={2:("I","同余与张量限制","Congruences and tensor restriction"),5:("II","渐近谱与 Euclidean 几何","Asymptotic spectra and Euclidean geometry"),9:("III","模渐近限制与高精度逼近","Modular restriction and high precision"),13:("IV","格点收缩与边界通量","Lattice contractions and boundary flux"),21:("V","双误差比较及其应用","Two-error comparison and its applications"),27:("VI","数域、赋值与外幂","Number fields, valuations and exterior powers"),32:("VII","互反律与类域","Reciprocity and class fields"),41:("VIII","模曲线与有限集上的算术作用","Modular curves and finite arithmetic actions")}
# Preserve the existing source filenames. LaTeX numbers chapters in reading order.
KEY={n:k for n,k in enumerate(ORDER,2)}
NUM={k:i for i,k in enumerate(ORDER,1)}
