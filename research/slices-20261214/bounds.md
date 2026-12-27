# 由末次分裂计算局部次数并加强全局界

## C12　逐根公式

以下结论依赖 C11。记 $\lambda_{ij}=\operatorname{ord}_z(y_i-y_j)$，
$$
 \tau_i=\max_{j\ne i}\lambda_{ij},\qquad d_i=\sum_{j\ne i}\lambda_{ij}.
$$
最后一次包含 $y_i$ 的分裂面有 $\lambda=\tau_i,\ T=d_i+\tau_i$，因为 $f$ 的每个线性因子贡献其与 $y_i$ 的差阶，而自身贡献 $\tau_i$。该面标号为 $b$，故
$$
 e-d_i=(d_i+\tau_i)b/r.
$$
沿此根，$\operatorname{ord}_z f_y=d_i$，且 $dg/dz=-J/f_y$。于是 $\operatorname{ord}_z g(z,y_i)=e-d_i$。按全部 $M$ 个共轭根求和得
$$
 I(f,g)=\ell\mu=\sum_i(e-d_i)
 =\frac b{r+b}\left(Me+\sum_i\tau_i\right).
$$
等式适用于有多个解析分支的切片。因为 $\tau_i\le d_i\le(M-1)\tau_i$，消去 $\tau_i$ 给
$$
 \boxed{\displaystyle \frac{eM^2 b}{(r+b)M-r}\le\ell\mu
              \le \frac{2eM b}{r+2b}.} \tag{C12}
$$
左端等号当且仅当每个 $i$ 对应的所有差阶相同，等价于首面即为末面。右端等号当且仅当 $M=2$，因为所有根差阶均严格正。若首面标号为 $b$，再由 C10 与 $\gcd(m,m(r+b)-1)=1$ 得
$$
 m(r+b)-1\mid er\quad\text{或}\quad m(r+b)-1\mid eb .
$$
特别地，对单特征对目标支，给定 $e$ 后可能的 $m$ 已限制为有限集合，且局部次数由左端等式确定。例如 $r=2,b=3,e=5$ 时，$5m-1$ 必须整除 $10$ 或 $15$，无正整数解。此排除不限于单项式尖点。

**反例。** 不能要求 $b\mid I(f,g)$。取
$$
 f=y^3-z^3y,\qquad g=y^4-\tfrac43 z^3 y^2+\tfrac29 z^6 .
$$
有 $J=4z^8/3$，边界 $(y^3,y^4)$，根为 $0,\pm z^{3/2}$。$M=r=3,b=4,e=9$，故 $I(f,g)=18$。在光滑支 $y=0$，其余根与它的接触阶未必属于自身的整数指数群。

## G6　代回全局边界求和

沿用 G3、G5 的全部几何输入和符号。$\ell k=m$，$M=rm$，故
$$
 \frac{\mu}{ek}\ge\frac{rmb}{(r+b)m-1}>\frac{rb}{r+b},\qquad
 \delta=\mu-ek>ek\frac{rb-r-b}{r+b}.
$$
对每条边界 $E_i$ 及其所覆盖分量的奇异参数 $t$，令
$$
 c^*_{it}=\max\left(c_t,\ 1+\left\lfloor
        e_i\frac{r_t b_t-r_t-b_t}{r_t+b_t}\right\rfloor\right).
$$
则 $\delta_y\ge c^*_{it}k_y-(k_y-1)$。当 $c^*_{it}=1$ 仍可用 G1 的 $\delta_y\ge k_y$。因此 G3 的求和界中可以逐条 $E_i$ 用 $\sum_t c^*_{it}$ 代替 $C_{j(i)}$，同时按新系数重算扣减指示量。若某个 $t$ 有 $m=1$ 的原像，在该点还可直接使用 C12 未放松的分母。

例如 G5 的同一分量两个不同参数均有 $(r,b)=(4,10)$。已有 $e\ge8$。在 $m=1$ 的那一点，
$$
 \delta\ge\left\lceil e(40/13-1)\right\rceil\ge17 .
$$
另一参数即使只有 $m>1$ 的原像，任取其一也有 $\delta>13ek/7\ge104/7$，故 $\delta\ge15$。其余项非负，得到
$$
                   N\ge1+8+17+15=41 .
$$
同一例也可独立地从 C11 重得 $e\ge8$。在 $m=1$ 点若首标号为十，则 $13\mid e$。否则首标号 $c$ 是首次出现的奇指数。所有子簇大小为偶数，故四片只能分成两个二片簇。首接触阶 $\lambda=e/(c+3)$ 至少为 $1/2$，因为两个不同首系数在换底下置换，非零者的轨道长为 $\lambda$ 的分母。于是 $e\le7$ 只可能是 $c=11,e=7$。子簇必标十，按 C11，
$$
       \eta=\frac{2(11-10)}{2(4+10)-4}=\tfrac1{12}.
$$
这迫使子簇接触阶为 $7/12$。四根的每个单根的 Puiseux 分母至多四，且每个二片簇的首系数非零、在绕行时与另一簇交换，所以每个单根的轨道长为二或四。两根差的分母只能整除四，矛盾。这个推导仍需 G5 提供至少一处 $m=1$。

这些全局例子均有明确的奇异支假设。若所有像支都光滑，C12 不直接约束它们；即使有奇异支，得到几何次数下界也不足以推出不存在反例。
