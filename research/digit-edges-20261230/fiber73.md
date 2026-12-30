# 单项式自同构降为穿孔底上的一次分式

## G4494a　公共开集的环

选整数 $i,j$ 使 $kj-ti=1$，并置 $y=a^i f^j$。则
$$
             a=v^j y^{-t},\quad f=v^{-i}y^k,\qquad
     \mathcal O(\mathcal T)=\mathbb C[v^{\pm1},(v-\gamma)^{-1},y^{\pm1}] .
$$
$y$ 是一般纤维的 Laurent 坐标。因 $v'$ 和 $v'-\gamma$ 均为单位，比较二者的 $y$ 次数得两者均只依赖 $v$。确实两项的差是非零常数，若有非零次数则须同次且消尽，不可能余下非零常数。再用对合性，得
$$
                 v'=\phi(v),\qquad y'=L(v)y^\varepsilon,
                 \qquad \varepsilon=1\ \text{或 }-1 .
$$
这里 $\phi$ 是一次分式，$L$ 是穿孔底上的单位。指数只能是正负一，因为复合两次后次数乘积为一。

## G4494b　体积在纤维方向的指数

令 $b=k+(r-1)t$。由 G4487，
$$
         \eta\sim v^{(1-r)j-i} y^b d\log v\wedge d\log y .
$$
记 $D_0=(1-r)j-i$，则
$$
 \mathcal J=\varepsilon
       \left(\frac{\phi(v)}v\right)^{D_0}
       \left(\frac{y'}y\right)^b\frac{v\phi'(v)}{\phi(v)} .
$$
直接由 G4485 和 G4493 计算同一函数的 $y$ 次数为
$$
             -t(e_a+I e_g)+k e_f=b(\varepsilon-1) .
$$
$L(v)$ 的微分在外积中消失，不要求 $L$ 为常数。
