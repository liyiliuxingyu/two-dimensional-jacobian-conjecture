# 宽度取等时的统一判据

## G1794a　两个次数都可变化

这里取 G1700 的 $\eta=1,\ r_0=0$，撤去 $C=2$。由 G889b、G1705 有
$$
       S=p+q=2c-3,\quad \{q,p\}=\{2A-1,2C\},
                \quad p>q\ge4,\quad k=S+2 .
$$
仍用 $\ell$ 表示无穷轴的首个奇次，令 $i=\lfloor a/B\rfloor$。由 G1702 有 $\ell+1\le i\le q-1$。假定左边取等，则
$$
                  D_a=\gamma X^{kq-a}(X+1)^{q-i},\quad\gamma\ne0 .
                                                               \tag{1794}
$$
确实 $D_a$ 被 $(X+1)^{q-i}$ 整除，次数至多 $N-a-i=kq-a+q-i$，故 $kq-a\ge0$。再使用零处的因子即得。这个次序也覆盖 $a=kq$。

## G1794b　可消去的第一层

重作 G1790，四换成 $q$，在 $s=R,1/R$ 处有 $\deg P=kq,\ \deg B_1=kq+1$，首系数为 $1,q$。$S$ 仍是奇数，故 $P$ 与 $Q$ 的奇偶性相反，$\phi$ 为偶式。由 (1794) 得
$$
     \Delta P\sim\gamma x^{kq-a},\qquad
                 \Delta B_1\sim(q-i)\gamma x^{kq+1-a}
$$
其中 $\sim$ 表示无穷处首项相同。若 $q\mid p-1$，按 G1791b 减去核元，G1792a 比较常数项仍适用。于是
$$
           q-i=q-\alpha a,\qquad
                       a=i(k-2/(S-1))<iB .
$$
与 $i$ 的定义矛盾。故得
$$
 \boxed{\qquad r_0=0,\quad\eta=1,\quad q\mid p-1
                     \ \Longrightarrow\ i\ge\ell+2 .\qquad}     \tag{1794a}
$$
