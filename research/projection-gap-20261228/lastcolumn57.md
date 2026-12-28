# 共同根的位移给出第二个次数界

## G3127a　清除斜率的极点

依 G3126 置 $K=k+1\le n,\ a\ge K$，写
$$
                      B=nL+s,\qquad 0\le s<n,\qquad L\ge\delta .
$$
沿 $Q=0$ 的任一分量，$w$ 的极阶不超过 $L$。否则若极阶为 $z>B/n$，则 $(n+1)z$ 严格大于 $B+z$ 和 $D$，与 $h(w)+Xw=Y$ 矛盾。其余有限曲线上 $w$ 都整。由此及 (3126a)，
$$
              P_0^{a/K}\mid Q^L(w-\lambda)
                        \quad\text{在 }\mathbb C[x,y]\text{ 中}.
$$
右侧非零，次数至多为 $LaM$。由 $A=C P_0^{ka/K}$ 知 $\deg A\le kLaM$，因此
$$
                  H\ge a(B-kL)M .                            \tag{3127}
$$

## G3127b　逼出唯一端点

由 (3125a) 和 $N=a\delta$ 必须有
$$
             2(B-kL)<1+\delta+B/a\le 1+\delta+B/K .
$$
然而
$$
 \begin{aligned}
       K(2(B-kL)-1-\delta)-B
            &=(2K-1)((n-K)L+s)+K(L-\delta-1) .
 \end{aligned}                                               \tag{3127a}
$$
若 $L>\delta$，右边非负。若 $(n-K)L+s\ge1$，右边也非负。因此必须
$$
                       K=n,\qquad B=nL,\qquad \delta=L .
$$
此时共同根已占去 $f$ 的 $n-1$ 次，剩下一个单根 $\mu$，由 G3117c 它必是 $f$ 独有的。由 G3126b，$W=\mu$ 有一个局部指数一的原像。$\pi,\chi$ 在 $\mu$ 的阶分别为 $D,a$，故 $a\delta$ 同时整除 $D$ 和 $a$。于是 $\delta=L=1$，$a\mid D=n+1$。又 $K=n\mid a$ 且 $n\ge2$，矛盾。
