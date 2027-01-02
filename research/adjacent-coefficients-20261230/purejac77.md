# 无需分式域的第二个行列式计算

## G4773a　保留一阶形式

在多项式环内令 $\lambda=r\,dM-M\,dr$。用 $[df,dh]$ 表示在 $dt\wedge dy$ 前的系数，第二项也允许是一般一阶形式。由 $M=2t-rB(w)$，
$$
 \lambda=2(r\,dt-t\,dr)-r^2B'(w)\,dw,\qquad
                 [dw,\lambda]=2r^3 .
$$
后一式由 $w=-r^2g$ 直接展开。若暂将 $c^{-1}$ 替换为自由参数 $k$，左减右还会有 $4t^2(ck-1)zr^2$，故必须用 $ck=1$。

## G4773b　两条行列式

由 $a=-gM^2$ 得
$$
                    r^2\,da=M^2\,dw-2rgM\lambda .
$$
分别与 $dw,\lambda$ 取外积，约掉非零多项式 $r^2$，得
$$
                 [dw,da]=4wM,\qquad [da,\lambda]=2rM^2 .
$$
最后在 $r\ell=p+a$ 上求导得
$$
         r^2\,d(M\ell)=(p+a)\lambda+rM(p'\,dw+da).
$$
这些式子在多项式环成立，未在任何点除以 $r$ 的取值。
