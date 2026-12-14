# 秩一切片的两类目标支都可逐支实现

这里补全前卷 C6、C7 的局部逆命题。采用 C8 的记号。固定 $f=x^2-y^h$，令 $x=y^d a(y)+z$。$z=0$ 是要求的光滑边界，$a(0)=\lambda\ne0$。换坐标的雅可比为一。结论只涉及光滑源上的有限芽。

## C9a　第一类及任意奇次尾项

任取奇数 $p\ge3$、偶数 $n\ge4$，令
$$
 h=r=M=2p,\quad d=p,\quad m=1,\quad b=p(n-1)+1 .
$$
给定任意本原收敛 $H$ 如 C8。由于 $\gcd(2p,b)=2$，其第二特征指数是任意首次出现的奇指数 $c>b$。则有这样的边界和解析 $g$ 实现所给目标支，局部映射次数为 $2b$。更精确地，$\lambda$ 有恰好 $n$ 个选择；固定 $\lambda$ 和根的标记后，$a$ 模 $y^{p-1}$ 唯一，余项任意。

**证明。** 置 $x=y^p u$，局部选定 $\theta(u)=(u^2-1)^{1/(2p)}$，以 $s=y\theta(a(y))$ 为边界参数。暂取 $\lambda\ne\pm1$。定义
$$
 \Psi(y,u)=y^{-b}H(y\theta(u)),\qquad
 q_i=y^{b-pi}\frac{\partial_u^i\Psi(y,a(y))}{i!}.
$$
后式正是 C8 的系数，因为 $u=a(y)+z/y^p$。对 $i<n$，$b-pi\ge1$。对 $i=n$，要求 $\partial_u^n\Psi(y,a(y))$ 至少为 $p-1$ 阶。

记 $\sigma=b/(2p)$，$\Phi=(u^2-1)^\sigma$。于是 $\Psi(0,u)=H_b\Phi(u)$。多项式
$$
 P_i=(u^2-1)^{i-\sigma}\Phi^{(i)},\qquad
 P_0=1,\quad P_{i+1}=(u^2-1)P_i'+2(\sigma-i)uP_i
$$
的 $i$ 次系数是 $\prod_{j<i}(2\sigma-j)$，因 $2\sigma=n-1+1/p$ 而非零。$P_n(\pm1)\ne0$ 由递推即得；$n$ 偶且 $\binom{\sigma}{n/2}\ne0$ 给 $P_n(0)\ne0$。对 $(u^2-1)\Phi'-2\sigma u\Phi=0$ 微分 $n+1$ 次，$W=\Phi^{(n)}$ 满足
$$
 (u^2-1)W''+2(n+1-\sigma)uW'+(n+1)(n-2\sigma)W=0.
$$
在常点 $W,W'$ 不能同时为零，否则由微分方程唯一性 $W$ 恒零。因此 $P_n$ 有 $n$ 个互异的许可根。

任选一根 $\lambda$。由隐函数定理，$\partial_u^n\Psi(y,a_*(y))=0$ 有唯一解析解 $a_*(0)=\lambda$。该方程左端分解为 $u-a_*(y)$ 乘单位，故恰好 $a\equiv a_*\bmod y^{p-1}$ 时 $q_n$ 全纯。此时 $\partial_u^{n+1}\Psi(0,\lambda)\ne0$，故
$$
 \operatorname{ord}q_{n+1}=b-p(n+1)=1-2p.
$$
C8 给出实现。按 C1，$\nu=2p-1$ 故局部次数 $1+2pn-\nu=2b$。这还说明固定直边界 $a(y)=\lambda$ 可能漏解。例如 $p=3,n=4$ 加入非零 $H_{11}$ 时，$P_4$ 对指数 $10/6,11/6$ 无公共根，必须调整 $a$ 的一次项。互素性见随卷精确复算。

## 一个完全多项式的模型

取 $p=3,n=4$，$\lambda$ 满足 $7\lambda^4-18\lambda^2+27=0$。写 $u=x/y^3$，
$$
 q=u^3-\lambda u^2+\frac{6\lambda^2-9}{7}u+\frac{-2\lambda^3+3\lambda}{5}.
$$
直接计算 $3(1-u^2)q'+10uq=(u-\lambda)^4$，$q(\lambda)=8\lambda(2\lambda^2-3)/35\ne0$。令 $T$ 为 $((u^2-1)/(\lambda^2-1))^{13/6}$ 在 $\lambda$ 的四次 Taylor 多项式，常数项取一。置
$$
 f=x^2-y^6,\qquad g=\tfrac12 y^{10}q(u)+y^{13}T(u),\qquad A=\lambda y^3.
$$
两项均为多项式。算子 $D=2x\partial_y+6y^5\partial_x$ 将 $y^w R(u)$ 送到
$$
 2y^{w+2}\big[3(1-u^2)R'(u)+wu R(u)\big].
$$
第二项括号因截断前恒零而被 $(u-\lambda)^4$ 整除，商次数至多一。于是 $Dg=(x-A)^4 V$，$V-1$ 只含权三项。边界像为 $((\lambda^2-1)y^6,q(\lambda)y^{10}/2+y^{13})$，故本原，特征为 $(6;10,13)$，局部次数二十。这里的雅可比沿边界消失，此多项式对并非 Keller 映射。

## C9b　第二类也允许任意给定目标支

任取 $d\ge2,\ h>2d$，奇数 $j\ge3$，$q=(j+1)/2$，$dn=hq-1$。按 C7 必有 $m=1$，
$$
 M=r=2d,\qquad b=dj,\qquad c=d(n-1)+1=dj+(h-2d)q .
$$
现在对任何具有这组特征的 $H$ 证明实现。置 $\Delta=h-2d$，令 $u=x/y^d$。在非零 $\lambda$ 附近选 $v=u^{1/d}$ 的一个分支，展开
$$
 \mathcal H=H\big(yv(1-y^\Delta/u^2)^{1/(2d)}\big),
 \qquad q_i=y^{-di}\partial_u^i\mathcal H(y,a(y))/i!.
$$
在 $c$ 次之前，非零 $H_k$ 只能有 $k=dL$。这一项给
$$
 H_{dL}(-1)^l\binom{L/2}{l} y^{dL+l\Delta}u^{L-2l}\qquad(l\ge0).
$$
$L$ 偶时无负幂；$L$ 奇时首个负幂在 $l=(L+1)/2$，相应 $y$ 阶随 $L$ 严格递增，从 $L=j$ 时的 $c$ 开始。因此 $c$ 次前的系数都是 $u$ 的多项式，次数至多 $n-1$，每项的 $y$ 阶至少为其 $u$ 次数乘 $d$。这保证 $q_i$ 对 $i<n$ 全纯。

在 $c$ 次，除被 $n$ 阶导数消掉的多项式外，恰有
$$
 C u^{-1}+H_c v^c,\qquad C=(-1)^q H_b\binom{j/2}{q}\ne0 .
$$
这里较高 $L$ 的非负幂若同阶也只进入该多项式。故 $y^{-c}\partial_u^n\mathcal H$ 解析，其在 $y=0$ 的值为
$$
 u^{-n-1}(C'+C''v^{dn+1}),\quad
 C'=(-1)^n n! C,\qquad C''=H_c\prod_{i=0}^{n-1}(c/d-i).
$$
两个系数均非零。选任一根 $v_0$，取 $\lambda=v_0^d$ 和相应标记。因 $v_0\ne0$，它也给出关于 $u$ 的单根。同第一类，取隐函数解模 $y^{d-1}$ 即令 $q_n$ 全纯；又 $\operatorname{ord}q_{n+1}=c-d(n+1)=1-2d$，故 C8 适用。

合并 C6、C7，在多特征对、秩一 Hessian 的范围内，两类数值条件已同时具有局部必要性和充分性。前卷 C7 保留了第二类在固定直边界上的多项式例子。逐支实现允许移动边界，不能据此认为原来给定的所有边界方程都能使用。
