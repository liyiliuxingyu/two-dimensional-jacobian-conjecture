# 开根后的有限正规化与缺失直线

## G318a　何时补入多条直线

沿用 [G317](cover20.md)。由
$$
 d(X\,dY+\epsilon T Z^n\,dZ)=0
$$
及仿射平面上闭多项式一形式正合，在 $w=0$，即 $Z=T^d R(1/T)$ 处取留数。$X\,dY$ 是 $L$ 上的多项式微分，留数为零，而 $(n+1)TZ^n dZ=d(TZ^{n+1})-Z^{n+1}dT$，故
$$
                    [L^{N-1}]R(L)^{n+1}=0 .                   \tag{318}
$$
在 $\mathcal S$ 上取覆盖 $\pi:\mathcal S'\to\mathcal S$，第二张图 $Z=z^d$，第一张图 $h^d=H$，重叠处 $h=Lz$。这是次数 $d$ 的循环覆盖，第二图已给出不可约性。$L\ne0$ 处用第二图，$L=0$ 处 $h$ 非零，故 $\mathcal S'$ 光滑。$\pi$ 在 $\mathcal D'=\{z=0\}$ 外无分歧，在其上指数 $d$。原来 $\mathcal A$ 的原像变成
$$
       \mathcal A_\lambda=\{L=0,\ h=\lambda\},\qquad
                       \lambda^d=\alpha ,
$$
共 $d$ 条互不相交的直线。复合 $F\pi$ 有限，次数 $dM$，源已正规。行列式零除子恰为 $(N-3)\mathcal D'$，因为在第二张图为 $-d\epsilon z^{N-3}$。

## G318b　每次保留一条就得到一张完整的平面

固定一个 $\lambda$。记 $\mathcal U_\lambda$ 为 $\mathcal S'$ 删去 $\mathcal D'$ 及所有 $\mathcal A_{\lambda'}$（$\lambda'\ne\lambda$）所得开集。此开集同构于 $\mathbb A^2$。

**构造。** 在无穷处以 $z=T R(1/T)^{1/d}$ 作 Laurent 反演，选常数根 $\lambda$。由 [G307c](../square-20261219/residue19.md) 或直接在 $d(Tz^{N-2})$ 取留数，
$$
 [z^{2-N}]T(z)=-[L^{N-1}]R(L)^{n+1}/(N-2)=0.
$$
用 $T_\lambda(z)$ 记幂次从一到 $3-N$ 的截断，首项是 $z/\lambda$。若在原式中用 $R(1/T)+w/T^N$ 代替 $R(1/T)$，最早改变反演的 $z^{1-N}$ 项。于是
$$
       z=1/x,\qquad T=T_\lambda(z)+y/z^{N-1},\qquad
       L=1/T,\qquad h=Lz,\qquad w=T^m z^d-\Phi(T)             \tag{318a}
$$
在 $x\ne0$ 用第二图，在 $x=0$ 附近用第一图。$x=0$ 时 $L$ 正则且为零，$h$ 取值 $\lambda$，$w$ 正则，因为 $T$ 与 $w=0$ 的精确反演只差 $O(z^{1-N})$，而 $w$ 对 $T$ 的导数最高为 $z^{N-1}$ 阶。特别有
$$
                   w_y|_{x=0}=-d\,\lambda^{1-m}\ne0 .
$$
逆向在 $z\ne0$ 取 $x=1/z,\ y=(T-T_\lambda(z))z^{N-1}$。在 $\mathcal A_\lambda$ 附近 $x=L/h$ 正则，上述带任意 $w$ 的反演说明 $y$ 沿该直线无极点。这里也可以在 $\mathbb C(w)((L))$ 中取 $h=\lambda+O(L)$ 核对。光滑曲面上有理函数在各素除子上无极点即正则。两个态射在稠密开集互逆，故为同构。

因此每张平面上的 $F\pi$ 都是多项式对，且
$$
            dX\wedge dY=-d\epsilon z^{N-3}dT\wedge dz
                         =-d\epsilon\,dx\wedge dy .
$$
只要 (317) 及两图正则条件有解，就得到非固有的 Keller 映射。此推论对任意满足 G317a 的整数成立，不意味着所有潜在反例已归入这组系统。

## G318c　拓扑及非固有值集

$\mathcal S'\setminus\mathcal D'$ 是 $d$ 张 $\mathcal U_\lambda$ 的并，任意两张不同平面的交为 $z\ne0$ 的 $(T,z)$ 图，即 $\mathbb A^1\times\mathbb C^\times$，亦是所有多重交。故由 van Kampen 定理其基本群平凡，紧支撑 Euler 数为 $d$。由限制后的无分歧循环覆盖，
$$
  \pi_1(\mathcal S\setminus\mathcal D)\simeq\mathbb Z/d,\qquad
  \chi_c(\mathcal S\setminus\mathcal D)=1,\qquad
  \chi_c(\mathcal S')=d+1 .
$$
在任一 $\mathcal U_\lambda$ 上，非固有值集恰是
$$
        \mathcal B=F(\mathcal D)\quad(d=1),\qquad
        \mathcal B\cup\mathcal E\quad(d>1),\qquad
        \mathcal E=F(\mathcal A).
$$
确实 $F\pi$ 有限，所有遗失极限都在所删边界。每个边界点也可从开平面趋近，所得序列在该平面中逃离所有紧集。$d>1$ 时额外的 $d-1$ 条直线均参数化同一个 $\mathcal E$，其上 $F\pi$ 无分歧。同一曲线还由原平面的 $x=0$ 参数化。下章将证明 $\mathcal E$ 与 $\mathcal B$ 不同，并给出它们的交数。
