# 奇异像支的剩余逆像与几何次数下界

路线 C，2026-12-14。下文是手写推导。局部定理只需 C1 的有限解析芽假设与交数公式。全局推论另用该章开头的循环商边界输入和前卷《正规化浸入的非固有值曲线与纤维点数》的式 (1)。没有指定完整非固有值集的形状，也没有证明它必为空。

## G1　剩余逆像的 Milnor 数

在光滑统一化的原点，设有限芽 $(f,g)$ 满足
$$
 f(0,w)=w^M,\quad g(0,w)=H(w^m),\quad
 f_zg_w-f_wg_z=z^{e-1}U,\quad U(0)\ne0 .
$$
目标是奇异本原分析支 $(L,P)=(s^r,H(s))$，$r\ge2$，$L$ 为一般投影，$H$ 阶至少 $r$。按 C1 记 $m=\ell k,\ M=rm,\ I(f,g)=\ell\mu,\ n=e-1\ge1$，$\nu$ 是 $f$ 的 Milnor 数。也可直接取 $\ell=1$ 使用局部结论。令
$$
 \delta=\mu-ek,\qquad
 \beta_\zeta=\operatorname{ord}_s(H(s)-H(\zeta s))
 \quad(\zeta^r=1,\ \zeta\ne1),\qquad b=\min_\zeta\beta_\zeta .
$$
本原性保证所有差阶有限，$b$ 是首个不被 $r$ 整除的非零项指数。下文对 $\zeta$ 的和均去掉 $1$。

取支方程 $R(L,P)$，满足 $R(s^r,P)=\prod_{\zeta^r=1}(P-H(\zeta s))$。积在换根下不变，系数是 $L$ 的收敛级数。记 $\tau$ 为 $R$ 的 Milnor 数。沿目标支有
$$
 \operatorname{ord}_s R_P(s^r,H(s))=\sum_\zeta\beta_\zeta=\tau+r-1 ,
$$
最后一个等号由 C1 中的极曲线交数证明取 $R,L,P$ 代入 $f,z,w$ 得到。特别地 $\tau\ge r(r-1)\ge2$。

写 $R(f,g)=z^e A$。事实上，若左端 $z$ 阶为 $a\ge1$，则
$$
 J(f,R(f,g))=R_P(f,g)z^{e-1}U,\qquad J(B,C)=B_zC_w-B_wC_z .
$$
左端 $z$ 阶为 $a-1$，因为 $f_w(0,w)\not\equiv0$，右端为 $e-1$，故 $a=e$。比较首项给
$$
 -e M w^{M-1}A(0,w)=R_P(w^M,H(w^m))U(0,w).
$$
于是
$$
 I(A,z)=m(\tau-1)+1,\qquad I(A,f)=r\ell\delta .
$$
后式用 $R(0,P)=P^r$ 以及 $I(f,z)=M$。$A$ 非单位，不含 $z$，且约化，因为在 $z\ne0$ 处映射局部可逆。任一支都不含于 $f=0$，否则 $f=g=0$ 有一维纤维。

对每条 $A$ 的本原支，映到目标正规化的参数阶为 $q$，所以 $f$ 的阶是 $rq$，求和得 $\sum q=\ell\delta$。在这些支上有 $z J(f,A)=R_P(f,g)U$。记 $\tau_A$ 为 $A$ 的 Milnor 数。沿各支对 $A=0$ 求导得 $f'=z' J(f,A)/A_w$，取阶求和并用 $I(A,A_w)=\tau_A+I(A,z)-1$，有
$$
 \tau_A-1+I(A,f)=I(A,J(f,A))=(\tau+r-1)\ell\delta-I(A,z).
$$
故
$$
 \boxed{\tau_A=(\tau-1)\ell(\delta-k),\qquad \delta\ge k.}
$$
等号当且仅当剩余逆像 $A=0$ 在统一化上光滑。这里 $R$ 只取一条目标分析支，不能把交叉点处其他分析支的因子混入。

## G2　以各共轭差阶控制切片

在同样的量词下，令 $D=nM+1$。有
$$
 \boxed{\displaystyle r\nu\le\sum_\zeta\max(0,D-m\beta_\zeta).}
 \tag{G2}
$$
证明的关键是算出 $A$ 关于 $(z,w)$ 权 $(M,1)$ 的最低权 $v(A)$。置 $z=u^M T,\ w=uW$。因 $f=w^M+zB(z,w)$，方程 $f=u^M$ 除以 $u^M$ 后成为
$$
 W^M+T B(u^M T,uW)=1 .
$$
在 $(u,T)=(0,0)$ 附近取 $W(0,0)=1$ 的解析解，有 $W(u,0)=1$。此时 $f_w=u^{M-1}B_1$，其中 $B_1(0,0)=M$。保持 $u$ 不变，对 $T$ 微分，得
$$
 \partial_T g(u^M T,uW)=-u^M z^{e-1} U/f_w
 =-u^D T^{e-1} U/B_1 .
$$
积分给 $g=H(u^m)+u^D T^e V(u,T)$，$V(0,0)\ne0$。把它代入 $R$ 的根积。对应 $\zeta=1$ 的因子阶为 $D$，其余各因子关于 $u$ 的阶为 $\min(D,m\beta_\zeta)$。阶数相等时，常数非零的首系数与含 $T^e$ 的项不可能作为 $T$ 的函数恒等抵消。减去 $z^e$ 的阶 $Me$ 得
$$
 v(A)=\sum_\zeta\min(D,m\beta_\zeta)-M+1.
$$
这里取阶的系数环为 $\mathbb C\{T\}$。代换确实读出最低权，因为每个权 $h$ 的非零齐次部分变成 $u^h W^h Q(T/W^M)$，$Q$ 为非零多项式，$T/W(0,T)^M$ 在零点有一阶零点。

对一般常数 $\lambda$ 有 $v(A)=I(A,z-\lambda w^M)$。沿 $A$ 的每支，$f=w^M+zB$ 的阶至少是 $M\operatorname{ord} w$ 与 $\operatorname{ord} z$ 的较小者，一般 $\lambda$ 恰能使 $z-\lambda w^M$ 取到该较小值。若 $w$ 恒零，取其阶为正无穷。因而
$$
 r\ell\delta=I(A,f)\ge v(A).
$$
用 C1 的 $\ell\mu=D-\nu$ 即得 (G2)。差额恰为
$$
 \sum_\zeta\max(0,D-m\beta_\zeta)-r\nu=I(A,f)-v(A).
$$
不能将不等号直接改为等号。

**两个结果。** 若 $mb\ge D$，则 $\nu=0$，C2 迫使 $m=1,\ b=D$。所以总有
$$
 mb\le D,\qquad e\ge1+\left\lceil (b-1)/r\right\rceil .
$$
若 $b=r(e-1)+1$，则 $m=1,\nu=0$。再由 $v(A)\ge(r-1)mb-M+1$ 及 $\delta$ 为整数，
$$
 \delta\ \ge\ \left\lfloor\frac{(r-1)bk}{r}\right\rfloor-k+1.
 \tag{2}
$$
严格取整来自 $1/(r\ell)>0$。若 $k=1$，此界为 $\lfloor(r-1)b/r\rfloor$。对于 $r=2,b=3$ 和大的 $k$，应同时保留 G1。

## G3　对全部边界素曲线求和

设复平面 Keller 映射几何次数为 $N$，完整非固有值集的分量为 $B_j$。令 $S_j$ 为其正规化中对应奇异分析支的有限参数集，只有光滑分析支的自交点不计。记参数 $t$ 的重数和首特征指数为 $r_t,b_t$，置
$$
 c_t=\left\lfloor\frac{(r_t-1)b_t}{r_t}\right\rfloor,\quad
 C_j=\sum_{t\in S_j}c_t,\quad
 h_j=\max\left(\{0\}\cup\{\lceil(b_t-1)/r_t\rceil:t\in S_j\}\right).
$$
设边界素曲线 $E_i$ 映到 $B_{j(i)}$，边界正规化间的多项式次数为 $d_i$，横向指数为 $e_i$。则 $e_i\ge1+h_{j(i)}$。令 $\epsilon_j=1$ 若有 $c_t>1$，否则取零。全局有
$$
 \boxed{\displaystyle N\ge1+\sum_i
 \big[(e_i+C_{j(i)})d_i-\epsilon_{j(i)}(d_i-1)\big].}
 \tag{G3}
$$
证明如下。固定 $i$，在某一 $t$ 上求和有 $\sum_y k_y=d_i$。(2) 给 $\delta_y\ge c_t k_y-(k_y-1)$。若 $c_t=1$，G1 直接给 $\delta_y\ge c_t k_y$。所有需要扣减的项之和至多 $d_i-1$，因为次数 $d_i$ 的多项式导数在仿射直线上有 $d_i-1$ 个零点，按重数计。代回前卷的
$$
 N-1=\sum_i e_i d_i+\sum_i\sum_{y\in E_i}\delta_y
$$
即证。每条 $B_j$ 至少有一条边界素曲线覆盖，故还有只依赖目标的界
$$
 N\ge1+\sum_j(1+h_j+C_j).
$$
此式只给出必要条件。比如某分量含 $r=6,b=10$ 的支，单这一个参数使该分量至少贡献 $1+2+8=11$。若另知 $e_i=5$，相应 $E_i$ 至少贡献 $12d_i+1$。该例没有断言存在具有这些数据的全局映射。

## 算例与失败边界

运行同目录的 `python -B global.py`。四例均取 $\ell=1$。第一例为 $f=z+w^2,\ g=w^3+3zw/2$。后面三例取 $y=z+w^3,\ f=wy$，依次令
$$
 \begin{aligned}
 g_0&=y^2/2+w^3y-w^6/6,\\
 g_1&=g_0+wy^2+2w^4y/3-w^7/7,\\
 g_5&=g_0-w^5y^2/3+2w^8y/7-w^{11}/11 .
 \end{aligned}
$$
脚本以结式消去正规化参数得到 $R$。用关于 $w$ 的结式在 $z=0$ 的阶求局部交数时，先检查首多项式关于 $w$ 的首系数为局部单位，且在 $z=0$ 上两者没有其他公共根。前者保证用首多项式取商得到自由模，结式差一个单位就是第二多项式乘法的行列式。后者保证其余核的长度只来自原点。对目标坐标同理。用极曲线公式计算 Milnor 数，独立读取 $A$ 的最低权和 $I(A,f)$，得到下表。

| $(r,k,e)$ | 差阶 | $\mu$ | $\nu$ | $\delta$ | $\tau$ | $\tau_A$ | $I(A,z)$ | $I(A,f)$ | $v(A)$ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $(2,1,2)$ | 3 | 3 | 0 | 1 | 2 | 0 | 2 | 2 | 2 |
| $(2,2,3)$ | 3 | 8 | 1 | 2 | 2 | 0 | 3 | 4 | 3 |
| $(4,1,3)$ | 6,6,7 | 8 | 1 | 5 | 16 | 60 | 16 | 20 | 16 |
| $(4,1,3)$ | 6,6,11 | 8 | 1 | 5 | 20 | 76 | 20 | 20 | 18 |

第二例否定从 $\delta=k$ 直接推出 $k=1$。末例中 $D=9$，差阶 $11$ 必须截断才能读出最低权。后三例中 G2 均为严格不等式。这些精确计算仅核对四个解析芽，不证明全局可实现性或 G3 的一般性。

**为什么 G2 不能保留未截断的差。** 还有如下手证的整族。对任一正奇数 $a$，令
$$
 g_a=g_0+\frac{w^a y^2}{2-a}+\frac{2w^{a+3}y}{a+2}
              -\frac{w^{a+6}}{a+6}.
$$
直接作用 $y\partial_y-w\partial_w$ 得 $(y-w^3)^2(1+w^a)$，故 $(z,w)$ 坐标下行列式只差负号。两坐标轴上 $g_a$ 阶分别为二、六，所以 $I(wy,g_a)=8$ 且芽有限。限制在 $y=w^3$ 得
$$
 H(w)=\tfrac43w^6+\frac{32w^{a+6}}{(2-a)(a+2)(a+6)}.
$$
因此 $r=4,\ m=1,\ e=3,\ \nu=1$，差阶为 $6,6,6+a$。若去掉 G2 的正部运算，右端会是 $9-a$，当 $a\ge7$ 时小于左端 $4$。这也表明在固定局部次数下，局部假设本身不给末特征指数的统一上界。
