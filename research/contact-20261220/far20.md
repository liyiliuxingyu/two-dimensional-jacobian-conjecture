# 近支强迫同一分量中出现远支

## G327a　首式的第一项能有多迟

用 [G317](cover20.md) 的一般记号，(317b) 给出
$$
          A/A(0)\equiv (B/B(0))^{p/q}\pmod{k^{a+b}} .
$$
所以两边第一个非常数项的次数相同，记为 $\lambda$。因 $a=mi$ 或 $mi-1$，$b=mj$ 或 $mj-1$，且两种偏差各占一个，有 $a\ne b$。如果 $2\lambda>\max(a,b)$，将右边按二项式展开直到 $\max(a,b)$，此范围内只有线性项，迫使两次数相同，矛盾。故
$$
           \lambda\le\min\big(a,b,\lfloor\max(a,b)/2\rfloor\big).
$$
特别 G317a 表中七行均有 $\lambda\le N$。以下假定此界，定义
$$
      H_Y=\min_{\substack{l>0,\ [L^lw^j]Y\ne0}}
                          \big(l+N(q-j)\big).
$$
此处 $j$ 临时表示单项式指数。由权界及首式给
$$
           Nr+1\le H_Y\le\lambda(Nr+1)\le N(Nr+1).
$$
达到最小值的项必有 $1\le l\le N$。两项若同值，它们的 $l$ 模 $N$ 相同，故只能是同一项。称此唯一指数为 $l_Y$。同理定义 $H_X,l_X$。

## G327b　全局函数的零阶

在 [G325](ends20.md) 的两种剩余曲线上分别取
$$
 \begin{array}{c|ccc}
                   &w_* & L_* & s\\ \hline
  C_{\mathcal B} &-\Phi(t)&1/t&t\\
  C_{\mathcal E} &t&0& t=-\alpha s^N
 \end{array}
$$
末列说明无穷处选用的参数，局部参数是 $1/s$。$w$ 在 $\mathcal S$ 上处处正则，在第二图直接用 $T^m Z-\Phi(T)$。故 $w-w_*$ 在所有有限参数处无极点。

近支上 $L=\rho/s+O(s^{-2})$，$w/s^N,w_*/s^N$ 首项均为 $-\alpha$。$\mathcal E$ 情形只需 $\rho\ne0$，这由 G325c 知道。$\mathcal B$ 情形另假定 $\rho^{l_Y}\ne1$。于是
$$
         Y(L,w_*)-Y(L_*,w_*)
$$
的首幂恰为 $s^{Nq-H_Y}$。这是 G327a 的唯一项，系数中含 $\rho^{l_Y}$ 或 $\rho^{l_Y}-1$。另一方面，$Y(L,w)-Y(L,w_*)$ 中提出 $w-w_*$ 后的商首幂恰为 $s^{N(q-1)}$，由 $Q$ 的最高项唯一贡献。因 $Y(L,w)=Y(L_*,w_*)$，便有
$$
                 \operatorname{ord}(w-w_*)=H_Y-N>0             \tag{327}
$$
且差不恒零。若用 $X$ 计算且相应首系数也非零，得到相同的值。特别对 $\mathcal E$，近支总数 $n\ge1$，故 $H_X=H_Y$，并由模 $N$ 同余得 $l_X=l_Y$。

对于 G317a 的七行，附加的 $\mathcal B$ 检查均通过。具体以 G325c 的 $J$ 计算
$$
 \gcd_{\mathbb Q[u]}\left(
       \frac{J(u)-J(1)}{(u-1)^e},\,u^l-1\right)=1,
              \qquad 1\le l\le N .
$$
只需 $(N,n)=(4,1),(5,2),(6,1),(6,3)$ 四组。对于任意 $n=1$ 也可直接证明，若 $|\rho|=1$ 且 $J(\rho)=J(1)$，则 $|N+1-\rho^N|=N$，迫使 $\rho^N=1$，进而 $\rho=1$。

## G327c　分量次数的限制

在远支上 $w-w_*$ 的极阶至多为 $\sigma$，即 $\mathcal B$ 情形为 $N$，$\mathcal E$ 情形为一。故按 G326a 的逐分量记号，凡有近支的分量都满足
$$
             \sigma v_C\ge (H_Y-N)u_C
                                \ge (N(r-1)+1)u_C .            \tag{327a}
$$
这是在同一条完备不可约曲线上比较零、极总阶。特别在上述适用范围内，所有伴随分量均有远支。与 (326a) 合用，
$$
 \begin{aligned}
   C_{\mathcal E}:\quad &l_C\ge H_Y u_C,\qquad
                  D_C\ge(Nr+1)v_C ,\\
   C_{\mathcal B}:\quad &l_C\ge\lceil H_Y u_C/N\rceil,\qquad
                  D_C\ge N(Nr+1)v_C .
 \end{aligned}
$$
这里 $u_C=0$ 也可用，因为 $l_C>0$。全体 $\mathcal E$ 分量相加，还得到 $n H_Y\le M-1$。这几条约束对同一分量中多条近支合并的情形仍适用。无穷处的接触没有迫使它们必须合并。

核验代码见 [ends20.py](ends20.py) 与[记录](ends.log)。一般 $(N,n)$ 超出上列四组时，$\mathcal E$ 的论证只需 $\lambda\le N$，$\mathcal B$ 的论证还须独立保证所用单位根条件。
