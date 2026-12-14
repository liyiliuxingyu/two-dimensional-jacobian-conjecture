# 第一条 Newton 边给出的整除条件

## C10　严格斜率与临界斜率

沿用 C8，在边界上已使 $f(0,y)=y^M$。记 $B=mb$（本章是整数），$N_0=M+B-1$，$e=n+1$。在固定坐标中写
$$
 f=y^M+\sum_{i\ge1}z^i f_i(y),\qquad
 \rho=\max_{i\ge1}\frac{M-\operatorname{ord}f_i}{i}.
$$
只计非零系数。若所有 $f_i$ 的阶都至少为 $M$，则 C8 的 $q_e$ 不会有极点，故存在正的最大值，且 $\rho\le M$。令 $\rho=a/k$ 为既约正分数；本章 $k$ 是斜率分母。置 $z=y^\rho u$，首项写作
$$
 f=y^M\big(P(u^k)+\text{正阶项}\big),\qquad
 P(0)=1,\qquad 1\le\deg P\le A=\lfloor M/a\rfloor .
$$
这里取 $y^{1/k}$ 的幂，并按 $u$ 逐项读系数。C8 给 $\operatorname{ord}q_i\ge B-\rho i$，故
$$
 \rho\ge N_0/e .
$$

1. 若严格大于，则 $P=R^{r/\gcd(r,b)}$，其中 $R(0)=1$。特别地 $a\le m\gcd(r,b)$。
2. 若相等，则 $k\mid e$ 且 $a\mid M$ 或 $a\mid B$，亦即 $N_0\mid eM$ 或 $N_0\mid eB$。此时
$$
 \boxed{\displaystyle \nu=(M-1)(Mk/a-1).} \tag{C10}
$$
3. 特别地，若 $m=1$ 且 $\gcd(r,b)=1$，则第二项中的整除条件和 Milnor 数公式必成立，其中 $a/k=N_0/e$。不要求支解析等价于单项式支。

## 证明

记 $v=u^k,\ C=\lfloor B/a\rfloor,\ K=\lfloor e/k\rfloor$。因 $e/k\ge N_0/a$ 且 $M\ge a$，有 $C\le K$。记 $Q$ 为 $P(v)^{b/r}$ 截至次数 $C$ 的多项式。在 $z=y^\rho u$ 后，C8 的级数首项为 $H_b y^B P(u^k)^{b/r}$。对于 $i=kt\le e$，若 $B-at<0$ 且 $i<e$，则 $[v^t]P^{b/r}$ 必为零。若 $i=e$ 且 $\rho>N_0/e$，则 $B-at<1-M$，同样消失。

**严格情形。** 于是 $P^{b/r}-Q=O(v^{K+1})$。考虑
$$
 W=rPQ'-bP'Q .
$$
$W$ 在零点至少 $K$ 阶且次数至多 $A+C-1$。由 $N_0<a(K+1)$ 得 $M+B\le a(K+1)$，所以 $A+C\le K+1$。若取等则 $M=aA,B=aC$。此时即使两多项式都达最大次数，最高项亦因 $rC-bA=0$ 消失。故 $W=0$，从常数项和导数得 $Q^r=P^b$，唯一分解即给第一项。

**临界情形。** 此时 $e\rho=N_0$，故 $k\mid e$，$K=e/k$，$B-aK=1-M<0$。C8 迫使 $P^{b/r}-Q$ 恰为 $K$ 阶。于是 $W$ 恰为 $K-1$ 阶，$\deg P+\deg Q\ge K$。令 $\alpha=M-aA,\ \gamma=B-aC$，则
$$
 0\le\alpha+\gamma=1-a(A+C-K)\le1 .
$$
这给出整除性。当 $A+C=K+1$ 时必有 $a=1,\alpha=\gamma=0$，同样消去最高项。因此 $W$ 是非零单项式。由 $P(0)=Q(0)=1$ 知二者没有重根或公共根。还知 $M-a\deg P\le1$，因为 $M+B-a(\deg P+\deg Q)\le1$。

置 $z=t^a,y=t^k Y$。约去 $t^{kM}$，$f$ 在 $t=0$ 的首面为 $Y^M P(Y^{-a})$，这是次数 $M$ 的首一多项式。刚证明的性质保证其根全部单，包括可能出现的零根。故用隐函数定理得到全部 $M$ 根，任意两根之差有 $t$ 阶 $k$。Weierstrass 分解除去单位后，$f_y$ 沿每根有阶 $k(M-1)$。取积再除以换底次数 $a$ 得 $I(f,f_y)=Mk(M-1)/a$。由 C1 的 $I(f,f_y)=\nu+M-1$ 即得公式。

**互素且一次标记。** 若出现严格情形，第一项给 $a=1,P=(1+\lambda v)^M$，$\lambda\ne0$。首面即 $(y+\lambda z^k)^M$。以 $y'=y+\lambda z^k$ 替代 $y$，保持边界标记与雅可比条件，所有高权项保持高权，新 $\rho$ 严格下降。若仍严格，则仍为正整数的倒数，分母严格增大且有上界 $e/N_0$。有限步必到达临界情形。坐标变换保持 $\nu$，全证。

## 例与限制

例如 $m=1,r=3,b=5$ 时有 $7\mid e$。$e=7$ 时 $\nu=4$；这里目标只有一个特征对，所以前卷 C6 对多特征对的第四层限制不适用。$m=1,r=6,b=10$ 时则不能直接套用互素结论。C9a 的 $n=4$ 模型给 $\rho=3=15/5$，C10 读得 $\nu=5$。C9b 的 $d=2,h=5,j=5,n=7$ 模型给 $\rho=2>13/8$，首面为平方，且 $13$ 不整除 $8\cdot4$ 或 $8\cdot10$。这给出了删去互素性后错误推广的局部反例。
