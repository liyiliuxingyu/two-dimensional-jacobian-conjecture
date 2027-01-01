# 全部次数共用的亏格系数

## G6975a　同时控制分母和原极阶

仍取实际超额的底值。G6959b 及 G6968 给
$$
          R_c\le u(B-1)\le u(B-1)D(a+h).
$$
将 G6974、G6972 与 $D\le x_0=B-K$ 合并，
$$
 \begin{aligned}
   D_c-2(n-1)\sum_\alpha E_\alpha
       &< u(B-4uK+1)D a +u^2 P h,\\
    P&=(1+1/u)x_0^2+(k/u)x_0-C(u,k).
 \end{aligned}
$$
核查 $h$ 系数时，正项为 $u x_0(u x_0-1)+u(B-1)x_0$，除以 $u^2$ 得 $x_0^2+(B-2)x_0/u$。代 $B-2=x_0+k$ 得式。

## G6975b　按高度总和归一

取
$$
           Y_*=\max\{0,\ B-4uK+1,\ uP/(4k+1)\}.
$$
由 G6970b，$\sum_\alpha E_\alpha\ge u(Da+(4k+1)h)$。因此
$$
         D_c\le\big(2(n-1)+Y_*\big)\sum_\alpha E_\alpha .
$$
有超额时严格，无超额时按 G6949 放宽即可。此式最初只需在 $B>K$ 计算，当 $B\le K$ 直接令 $Y_*=0$。

全局求和并用轴公式，
$$
              u(H+2B)\le
               2\left\lfloor\big(uB-1+Y_*/2\big)m/v\right\rfloor
                    +m+a_F .
$$
若有更好的逐组信息，仍以较强者为准。
