# 在第一坐标的每个根簇上反演

## G1978a　任意多特征对的输入

以下暂时只在光滑图上计算。$U(0,v)=v^{mr},\ V(0,v)=Y(v^m)$，$Y(T)=\sum y_h T^h$，$(T^r,Y(T))$ 为本原奇异像支。$r\ge2$，减去第一坐标的函数后，$y_h\ne0$ 只在 $h>r,\ r\nmid h$ 出现。特征指数记为
$$
    n_1<\cdots<n_c,\qquad d_0=r,\qquad
         d_i=\gcd(d_{i-1},n_i),\quad d_c=1 .
$$
即只记使最大公因数严格降低的项。假定 $dU\wedge dV=z^{e-1}E(z,v)\,dz\wedge dv$，$E(0,0)\ne0$。不再要求 G1970 的有限加权初式。

将 $U$ 按 $v$ 作 Weierstrass 分解，取 $mr$ 个关于 $z$ 的 Puiseux 根。没有重根，否则 $dU$ 在某支上恒零，该支只能是 $z=0$，与限制矛盾。按两两差的 $z$ 阶建树。在一个含 $N\ge2$ 个根的簇中，取它们第一次分裂的差阶 $q$。记分裂前共用的截断为 $P_*(z)$，仅含次数小于 $q$ 的项。置
$$
 z=u^D,\qquad v=P_*(u^D)+u^{Dq}y,\qquad
        U=u^{S}\big(P(y)+O(u)\big),\qquad S=D\sigma .
$$
$D$ 取足够大的公分母倍数，特别令 $r\mid S$。由乘积，$P$ 为次数 $N$ 的多项式，根及重数恰为各个子簇的首系数和大小，$\sigma$ 为各根与一般截断的差阶之和。顶簇处 $\sigma=mr q$。从一次分裂到某个大小 $N'$ 的子簇的下一次分裂，$\sigma'=\sigma+N'(q'-q)$。此处的根簇若指全树起点，将称为顶簇。

## G1978b　一个与分裂位置无关的微分方程

记
$$
      L=De+Dq-S,\qquad K=\frac{e+q}{\sigma}=1+L/S .
$$
在 $P(y)\ne0$ 处写 $U=x^S$，取 $u=x\lambda+O(x^2)$，$\lambda=P^{-1/S}$。取根后反演的每个系数满足 $[x^j]V=\lambda^j R_j(y)$，$R_j\in\mathbb C(y)$。这是因为先将 $U/u^S$ 除以 $P$ 再开常数项一的根，反演变量为 $x\lambda$。换二形式给
$$
          \left.\partial_y V\right|_x
              =c_0 x^L P^{-K}+O(x^{L+1}),\qquad
                        c_0=D E(0,0)/S\ne0 .
$$
故 $L>0$，$j<L$ 时各系数为常数。令 $F=P R_L/c_0$，有
$$
            F'-K\frac{P'}P F=1,\qquad [x^L]V=c_0 F P^{-K}.
                                                               \tag{1978}
$$
在任意有限点 $F$ 不会有极点，否则极项求导后无法抵消，因为 $K>1$。在 $P$ 的每个根上 $F$ 必有且只有一个单零，由最低项立即得出。由于真分裂至少有两个根，$F$ 次数至少二。比较最高项得到
$$
                \deg F=NK=:H\in\mathbb Z,\qquad
                        P^K\notin\mathbb C[y] .
$$
否则减去一个 $P^K$ 的倍数降次仍为特解，矛盾。特别 $F P^{-K}$ 在无穷处有非零极限，选根按一个固定局部支。
