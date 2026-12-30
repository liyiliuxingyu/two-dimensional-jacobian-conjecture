# 两个首系数给出的整数恒等式

## G4660a　对调变量再算一次外积

对 $v=f$ 有 $df\wedge db=f_x dx\wedge db$。由 G4658，
$$
           df'\wedge db'=-\epsilon f^{-K-2} df\wedge db,
                \qquad (f_x)'=C_2 f^{-K-e-2} f_x .
$$
这里 $(f_x)'$ 表示对函数 $f_x$ 拉回，不是对 $f'$ 求导。一般 $b,v$ 纤维有 $q$ 个点，对合逐点给另一纤维的全部点。对上式相乘并用 G4659 得
$$
       \Delta(\epsilon b v^{-K},v^{-1})
                   =C_3 v^{Kd-q(K+e+2)}\Delta(b,v) .
$$

## G4660b　先比较零端，再比较任意项

令 $b=0$，由 G4659b 左边与右边的多项式部分相差 $(-1)^{a-1} v^{-(2q-a-1)}$。故
$$
              \boxed{Kd=q(K+e)+a+1},\qquad C_3=(-1)^{a-1}.
$$
因为 $t\mid d,q$，还得 $t\mid a+1$。对 $\Delta$ 任意非零项 $b^j v^i$，另一非零项的指标为
$$
                     (j,\ 2q-a-1-Kj-i).
$$
这是对同一个 $b$ 次数的置换。两者的第二指标都在 $0$ 至 $q-1$，特别有 $Kj+i\le2q-a-1$。
