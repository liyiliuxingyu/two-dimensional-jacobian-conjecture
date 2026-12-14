# 推广到任意正权的次数与整除限制

设 $F=(F_1,F_2)$ 是复平面上的 Keller 映射。固定 $S_F$ 在 $L=F_1\to\infty$ 的一个高度展开，取其中所有指数大于 $-1$ 的非零项，记其最小公分母为 $D$，空集时令 $D=1$。固定任意多项式源坐标 $X,Y$，以当前坐标写 $F_1$。对任意正整数 $a,b$，令
$$
       N_{a,b}=\max_{[X^iY^j]F_1\ne0}(ai+bj).
$$

**命题。** 总有
$$
              D\mid N_{a,b},\qquad N_{a,b}>(a+b)D .
$$
因此，对任何由严格正权暴露的 Newton 多边形顶点 $(i,j)$，都有 $D\mid i$ 且 $D\mid j$。这里包括正权暴露边的两个端点。命题允许对每个给定的源坐标系分别应用。

证明沿用第一章的源图与微分等式。额外的困难在于，一个源坐标的真正首项可能是两种一般线性坐标相减后才出现的低阶项。因此必须重新控制两个给定坐标的首项。以下先处理非零标号，从而得到顶点整除，再用顶点整除处理零标号。

## 用单项式曲线代替一般直线

先设 $\gcd(a,b)=1$。令 $Q=Y^a-\lambda^a X^b$，其中 $\lambda\in\mathbb C^*$ 为一般常数。其零集由
$$
                   (X,Y)=(t^a,\lambda t^b)
$$
参数化。记 $W$ 为 $F_1$ 的最高 $(a,b)$ 权齐次部。因 $W(1,\lambda)\ne0$ 对一般 $\lambda$ 成立，$W,Q$ 无非零共同零点，且参数曲线上的 $F_1$ 次数正是 $N=N_{a,b}$。

映射 $(F_1,Q)$ 有限。事实上 $\mathbb C[X,Y]/(W,Q)$ 有限维，故每个足够高权的单项式可写为 $U W+V Q$，其中各项权相同。代入 $W=F_1-(F_1-W)$，按权归纳即得 $\mathbb C[X,Y]$ 是 $\mathbb C[F_1,Q]$ 的有限模。因此 $(F_1,F_2,Q)$ 亦有限。记闭像的本原不可约方程为
$$
                   P(L,H,T)=\sum_{j=0}^k P_j(L,H)T^j .
$$
则 $V(P_0)=F(\{Q=0\})$ 且 $S_F\subseteq V(P_k)$。后一包含来自 $(F_1,Q)$ 有限，故 $F$ 的目标值有界而源点逃向无穷时，必有 $|Q|\to\infty$。一般纤维上 $P$ 的各根恰为各不相同的 $Q$ 值。在以下乘积中，每个根任选一张实现它的逆像片即可，不必额外假定 $Q$ 分开全部逆像。

使用第一章坐标族
$$
 L=s^d,\qquad H=h(s)+s^{-\alpha}z,\qquad
 \beta=d-\alpha>0,\qquad s=\eta^{-m}.
$$
保留第一章的前缀条件，即 $h$ 的非零项指数均严格大于 $-\alpha$，且它们与 $d$ 的最大公因数是一。取充分可除的 $m$，使 $m\alpha$ 为整数且所有逆像具有整数幂展开。对每个 $Q$ 根写 $Q=\eta^c(f+O(\eta))$。若能证明所有 $f$ 在有限标号 $e$ 上方均无极点，则由第一章相同的韦达乘积与首项取根论证，$e$ 若来自 $S_F$，也必来自上述参数曲线的像。

## 给定坐标的首项

在每张逆像片上，必要时交换 $X,Y$，令 $X$ 具有最大的极阶 $p>0$。交换时相应交换 $a,b$、把 $\lambda$ 换为相应的非零参数，$Q$ 只差常数倍。精确源图与首系数恒等式为
$$
 \begin{gathered}
 X=u^{-p},\qquad Y=\sum_{j>q}c_j u^{-j}+\xi u^{-q},\qquad
 u=\eta(v_0+O(\eta)),\qquad \xi=\xi_0+O(u),\qquad q\le p,\\
 [u^{-md}]F_1=A(\xi)^d,\qquad v_0^m=A(\xi_0),\qquad
 z=v_0^{-m\beta}T(\xi_0),\\
 p+q=m\beta,\qquad T'-\beta(A'/A)T=c\ne0 .
 \end{gathered}
$$
$A$ 为非零多项式，$T$ 为多项式。若 $A$ 在一点有 $j$ 重根，则 $T$ 在那里为简单零，且 $\beta j\ne1$。这些恒等式的推导只用 $X$ 在本片有极点，不要求它在其他片上有极点。

一般 $\lambda$ 下，$Q$ 的两个单项式即使同阶也没有首项抵消。对于每张片，只需排除首系数之比等于 $\lambda^a$ 的有限多个选择。$X$ 本身的首系数为 $v_0^{-p}$。在 $e\ne0$ 时，或 $\beta\ge1$ 且 $e=0$ 时，由第一章已知 $v_0$ 不可能在 $e$ 上方为零。若 $Y$ 具有常系数首项 $c_j u^{-j}$，则 $j>0$ 时其首系数在 $e$ 上方无极点，$j\le0$ 时 $Q$ 的首项只来自 $X$。若 $Y$ 的首项是 $\xi u^{-q}$ 且 $q\le0$，也只须考察 $X$。余下的情形正是
$$
                      X=u^{-p},\qquad Y=\xi u^{-q},\qquad p\ge q>0.
$$

记 $\delta=\deg A$。由 $F_1(u^{-p},\xi u^{-q})$ 的最高极阶项为 $A(\xi)^d u^{-md}$，最高 $\xi$ 次项来自一个单项式 $X^iY^{d\delta}$，满足
$$
                     pi+qd\delta=md,\qquad q\delta\le m.                   \tag{1}
$$
它所对应的 $(i,d\delta)$ 是正权 $(p,q)$ 暴露面的一个端点。要使 $Y$ 的首系数 $\xi_0/v_0^q$ 在 $e$ 上方有极点，必须 $\xi_0\to\infty$。若 $A$ 为常数，则 $T$ 是一次式，$z$ 随之趋于无穷。因此还必须
$$
                         \delta>0,\qquad q\delta<m.                      \tag{2}
$$

## 非零标号与顶点整除

先设 $e\ne0$。若 (2) 成立且 $\xi_0\to\infty$，由 $z^m=T(\xi_0)^m/A(\xi_0)^{m\beta}$ 有
$$
                k:=\deg T=\beta\delta=(p+q)\delta/m<1+p/q .
$$
这里 $k\ge1$，因为 $A$ 的根均为 $T$ 的根。若 $k=1$，则 $T'-\beta(A'/A)T$ 在无穷远处常项消去、趋于零，矛盾。

另一方面，每个 $\omega^p=1$ 给出保持源点不变的替换
$$
                (u,\xi)\longmapsto(\omega u,\omega^q\xi).
$$
在第一章的记号中写 $E=u^{md}F_1/A^d$，则 $E(\omega u,\omega^q\xi)=E(u,\xi)$。由 $u^{md}F_1$ 的常项可知 $A^d$ 在 $\xi\mapsto\omega^q\xi$ 下乘以 $\omega^{md}$。再按前缀指数降序作第一章逐项相减的计算，每个 $A^j$ 对应 $h_j\ne0$ 的项时，均乘以 $\omega^{mj}$。具体地，已处理各项 $h_j u^{-mj}A^jE^{j/d}$ 在上述替换下不变，故余式的不变性给出下一系数的相同变换律。由最大公因子条件，
$$
                      A(\omega^q\xi)=\omega^m A(\xi).
$$
因此 $H-h(u^{-m}AE^{1/d})$ 的 $u^{m\alpha}$ 系数乘以 $\omega^{-m\alpha}$，而 $T$ 为此系数乘 $A^d$。于是
$$
                    T(\omega^q\xi)=\omega^{p+q}T(\xi).
$$
比较最高次项得 $k\equiv1\pmod{p/\gcd(p,q)}$。这与
$$
             1<k<1+p/q\le1+p/\gcd(p,q)
$$
矛盾。故对非零有限标号，$Q$ 的各个首系数均无极点，非零标号必传递到参数曲线像。

若指定高度在指数大于 $-1$ 处有非零项，取其最后一项 $e L^\gamma$。以前面的全部非零项作前缀，$d$ 取前缀的最小公分母，$\alpha=-d\gamma$。此时 $\beta>0$，且 $e\ne0$。刚证明的传递说明参数曲线的某条展开具有相同的前缀和最后一项。其指数均属 $\frac1N\mathbb Z$，故 $D\mid N$。若截断为空，则整除自动成立。由齐次性，整除从互素的正权推广至全部正整数权。

对任何严格正权暴露的顶点 $(i,j)$，存在一个开正权锥，其中 $N_{a,b}=ai+bj$。边的端点也可稍微扰动原权，使其单独暴露。在锥内取一个整数向量的充分大倍数，分别加上两个坐标单位向量仍留在锥内。由三个权次数均被 $D$ 整除，作差得 $D\mid i$ 且 $D\mid j$。

## 零标号与严格下界

现在取 $d=D$，$h$ 为全部截断，设 $\beta\ge1$。考虑有限标号零。如有 (2) 中的极点障碍，则 (1) 给 $i>0$，且刚证明的顶点整除给 $i\ge d$。因 $\delta\ge1$，
$$
                  m=p(i/d)+q\delta\ge p+q=m\beta\ge m.
$$
等号迫使 $\delta=1,\ \beta=1$。这与 $A$ 每个 $j$ 重根都满足 $\beta j\ne1$ 矛盾。因此零标号也可传递到参数曲线像。

最后用方向变化。对一般 $\lambda$，在参数曲线 $(t^a,\lambda t^b)$ 上，固定 $L=F_1(t^a,\lambda t^b)$ 时有
$$
    \left.\frac{\partial F_2(t^a,\lambda t^b)}{\partial \lambda}\right|_L
        = \frac{a J_F t^{a+b-1}}{\partial_t F_1(t^a,\lambda t^b)}
        \sim c(\lambda)t^{a+b-N},\qquad c(\lambda)\ne0 .
$$
这里 $J_F$ 指当前源坐标下的常 Jacobian 行列式。若截断非空，该曲线像的一支已固定到最后一项 $e L^\gamma$。这是有限个解析系数等式，在一般 $\lambda$ 小盘上可固定一种根标记同时实现。比较导数首项即得 $\gamma>\gamma_*=-1+(a+b)/N$。

若 $N\le(a+b)D$，在 $L$ 指数 $\gamma_*$ 处取 $d=D$，前缀为整个截断，空截断时取 $h=0$。此尺度 $\beta=D(1+\gamma_*)\ge1$，且固定的 $S_F$ 高度在此指数标号为零。因此参数曲线像的一支也必须以整个截断开头，并在 $\gamma_*$ 处取零系数。再次固定一种解析标记，逐项对 $\lambda$ 求导，导数在 $L^{\gamma_*}$ 处的系数必须为零，矛盾。故 $N>(a+b)D$。齐次性推广到不互素权，即得命题。

## 最高权齐次部也是完整的幂

上述讨论还给出
$$
                        \operatorname{in}_{a,b}(F_1)=G(X,Y)^D
$$
对某个多项式 $G$ 成立。只须处理非空截断和互素正权。仍记左侧为 $W$。在一般 $\lambda$ 小盘上固定实现整个截断的解析标记，取
$$
  s=F_1(t^a,\lambda t^b)^{1/D}
     =t^{N/D}A_*(\lambda)E_*^{1/D},\qquad
  A_*^D=W(1,\lambda),\quad
  E_*=\frac{F_1(t^a,\lambda t^b)}{t^N W(1,\lambda)} .
$$
将截断写成 $\sum h_k s^k$。由 $E_*=1+O(t^{-1})$ 的展开系数为 $\lambda$ 的有理函数，按指数降序逐项从 $F_2(t^a,\lambda t^b)$ 减去已知项，比较 $t^{kN/D}$ 系数，得到对每个 $h_k\ne0$ 都有 $A_*^k\in\mathbb C(\lambda)$。由 $D$ 最小得 $A_*\in\mathbb C(\lambda)$，进而 $A_*\in\mathbb C[\lambda]$。

写 $W(1,\lambda)=\lambda^{j_0}R(\lambda^a)$，其中 $j_0$ 为最低 $Y$ 次数且 $R(0)\ne0$。因它是 $D$ 次幂，$D\mid j_0$ 且 $R$ 每个非零根的重数都是 $D$ 的倍数，故 $R$ 也是 $D$ 次幂。若 $r=\deg R$、$i_0$ 为 $W$ 的最低 $X$ 次数，则
$$
                 W(X,Y)=X^{i_0}Y^{j_0}X^{br}R(Y^a/X^b).
$$
已知 $D\mid i_0$，并有 $D\mid r$，故将 $R$ 的多项式 $D$ 次根重新齐次化即得 $G$。
