# 首次越过二倍间距的项

## G4837a　保持 $\beta$ 不动

在 G4833 中置 $u=\theta H,\ v=\theta^2H,\ w_*=\theta^3 H$。以 $\ell$ 为变量，写 $F=H^2+\ell F_1+\ell^2 F_2+\ell^3 F_3+\cdots$。因 $z=D\ell$，这也是 G4836 的展开。逐次比较得
$$
 \begin{gathered}
      F_1=A H u,\quad F_2=B u^2+C H v,\\
      A=2/(1-\beta),\qquad B=(6A-A^2)/(2(1-\beta)),\quad C=A/(1-\beta).
 \end{gathered}
$$
三阶式为
$$
      2(1-\beta) H^2 F_3=\theta(2H^2 F_2+F_1^2)-2F_1 F_2 .
$$
故 $F_3$ 是 $u^3/H,uv,H w_*$ 的线性组合，第一项的系数为
$$
                   E_*=(2B+A^2-AB)/(1-\beta)\longrightarrow4 .
$$

## G4837b　短段系数

除 $u^3/H$ 外以上各项次数至多为 $2D$。在 $2D<k<3D$，展开 $1/H$ 的前三列得
$$
 \begin{aligned}
       -[u^3/H]_k
       &=1+(k+2D-2)m\\
       &\quad +\left(\tfrac12 k(k-3)+Dk-D^2+1\right)m^2 .
 \end{aligned}
$$
其中二次系数由 $\binom{k-2D-1}{2}+3D(k-2D-1)+3D^2$ 得到。即使 $k=2D+1$，二项式下标越界取零后也正确。
