# 参数趋于非零值时的两个次数界

## G3252a　两个外积使用相同的接触阶

若 $w$ 次数为零，在 $p+q>2$ 下其最高部是非零常数 $\lambda$。事实上由 $X,Y$ 最高部成比例，代入 (3250a) 得此最高部是非零一元多项式的根。若 $p=q=1$，域包含结论自动成立。记 $\deg(w-\lambda)=-\tau<0$，置
$$
      H=x-\deg J,\quad
      L(w)=w B_1'(w)-k B_1(w),\quad e=\operatorname{ord}_\lambda L .
$$
有 $wJ=-k+X L(w)$。用 G3208 的外积，$W(B_1,w^k)=w^{k-1} L(w)$，并按 $\deg[J,w]=\deg[J,w-\lambda]$ 估计，得
$$
                   2H\le p+q-2+(e-1)\tau .
$$
再将第一项 $X B_1$ 作基准，新导数为 $J/X$，目标次数为 $-x,0$，而 $W(1,w^k)$ 在该点为单位。故
$$
                   2H\le p+q-2+x-\tau .                     \tag{3252}
$$

## G3252b　非常数项是否占优

若 $x>e\tau$，则 $wJ=-k+X L$ 的非常数项严格占优，给 $H=e\tau$。第一界变为 $H\le p+q-2-\tau$。若 $x\le e\tau$，则 $\deg J\le0$，$H\ge x$，第二界同样给 $H\le p+q-2-\tau$。因此 $\alpha\ne0$ 时与 G3251b 矛盾。此时 $w$ 也不能有负次数，否则 $X B_1$ 独自占优。故只余 $\alpha=0$。
