# 只有一条非零根轨道时的首面参数

## G2941a　只增加本地条件

在 G2920 至 G2928 的第一边取 $v=1$。这是本节的附加假设。它不要求只有一条非固有值曲线，也不要求这条边已经是 G251 的末边。用常数伸缩 $t$ 将唯一的 $\alpha_i$ 归一为一。保留 $R,K,j,W,\lambda_0,c_0,c_\infty$，简记
$$
 \lambda=\lambda_0,\qquad s=s_*=\frac{A_c-B}{W},\qquad
 \mu=\mu_1,\qquad \nu=\frac jW=\frac{1+Ks}{B}.
$$
特别 $s\ge1$。本节用整数 $s$，G2873 的开根变量另记。另置
$$
 d'=\gcd(j,W/\lambda),\quad e=\frac W{\lambda d'},\quad
 u'=\frac j{d'},\quad M=\frac{\mu}{\lambda},\quad a=u'M .
$$
此处 $d'$ 与粗截断的分母分开记。由 G2926，$e=e_*\ge2$。由 $W(b_0-a_0)-jc_\infty=-sW$，有 $\nu c_\infty=b_0-a_0+s\in\mathbb Z$。故
$$
      D=\frac{c_\infty}{e\lambda}\in\mathbb Z,\qquad
      \gcd(e,M)=1,\qquad \gcd(d',D,M)=1 .
$$
后两项来自 $\gcd(W,c_\infty,\mu)=\lambda$。于是 $\nu\mu=a/e$ 已为最简式。改变 Bézout 系数使 $c_\infty$ 改变 $W$ 的整数倍，故 $D\bmod d'$ 不变。

## G2941b　两端的符号

由 $L=B-K\mu>0$，
$$
        0<\frac ae<s+\frac1K,\qquad
        \frac{J_0}{W}=s-\frac ae,\qquad
        \frac{J_1}{W}=\frac ae-1 .
$$
等于一或 $s$ 的情形已经排除。故 $a>es$ 恰是此处只有一条 G251 边的条件。若 $a<e$，第一边的非零根方向不产生外端。若 $e<a<es$，零根和非零根方向的首面函数都有极点。正极阶未必都以同样的份额到达终式，需另查 G2930。
