# 从临界首值多取一次接触阶

## G3554a　首值所在的根

续 G3553。令 $\epsilon=-\rho=Bq-Ap>0$。因 $\deg J=-m<0$，
$$
       A_0(S)=S f'(S)-f(S)=J+X,\qquad
             \deg A_0(S)\le-\min(m,\epsilon).
$$
$\deg S=0$，故最高齐次部之比是非零多项式 $A_0(t)$ 的根，从而为某个非零常数 $\lambda$。由 $f(S)=-X-Y$ 还知 $f(\lambda)\ne0$。置 $\delta=-\deg(S-\lambda)>0$，$h=H-R$。$A_0$ 次数为 $d$，在某个重数 $R$ 的实际根上至少用去 $R-1$ 个重数，故 $\lambda$ 在 $A_0$ 中的重数至多 $h+2$。由一元因式分解
$$
                         (h+2)\delta\ge\min(m,\epsilon).
$$
这里允许 $J$ 与 $X$ 同次相消。

## G3554b　改用平移后的根

用 [G3464](../axis-20261229/logarea60.md) 的第二个外积，左边把 $\omega_S$ 换成 $\omega_{S-\lambda}$，故右边同时乘 $S/(S-\lambda)$，该因子次数为 $\delta$。得到
$$
                        2m-\epsilon+\delta\le p+q-2 .        \tag{3554}
$$
定义 $L=l/R\ge1,\ \alpha=C-l,\ \beta=A-l,\ w=B-D$，前三个量为整数且 $\alpha,\beta\ge0$。换用归一化的
$$
       z=m/p,\qquad r=q/p=C/D,\qquad g=\delta/p+\beta .
$$
则 $z\ge\alpha+L$，$\epsilon/p=\alpha-\beta+wr$。为与 (3554) 矛盾只需
$$
                     2z-\alpha+g\ge1+(w+1)r .               \tag{3554a}
$$
