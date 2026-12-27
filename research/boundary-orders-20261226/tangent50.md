# 临界像每条远支上的严格上界

## G2185a　归一化后的切向参数

记 $w_*=-\Phi(t)$，$P=X(0,w),\ Q=Y(0,w)$。在 $t=\infty$ 解
$$
         P(w_E)=\bar X(t),\qquad w_E/w_*\longrightarrow1,
         \qquad \eta=1/w_*,\quad s=w_E/w_* .
$$
由 [G319a](../contact-20261220/contact20.md)，
$$
      w_*^{-q}(\bar Y(t)-Q(w_E))
            \text{ 的 }1/t\text{ 阶为 }\beta=N(p+q-1)+1 .
$$
特别 $\beta>N\max(p,q)$。$\eta$ 在 $1/t=0$ 处有 $N$ 阶。任选局部参数 $\xi$ 使 $\eta=\xi^N$，以下的阶均相对于 $\xi$，与 $1/t$ 的阶相同。

存在最小的正整数 $h$ 使 $N\nmid h$ 且 $[\xi^h]s\ne0$，并有
$$
           H_*=\max(H_X,H_Y)\ \le\ h\ <\ N\min(p,q).          \tag{2185}
$$
比较 $\bar X$ 和 $P(w_*)$，按 G2182a 的定义可得 $s-1=O(\xi^{H_X})$。对 $Q$ 用同一比较，误差在 $\beta$ 阶，因而 $s-1=O(\xi^{\min(H_Y,\beta)})$。这里 $H_X,H_Y<\beta$ 可直接由 G327a 的 $\lambda\le\min(a,b)$ 和 $p+q-1=r(a+b)+n$ 得到。

## G2185b　只须检查一个目标

例如 $p\le q$，若 $s$ 到 $Np$ 阶为止仅含 $\xi^N$ 的幂，$P(s w_*)$ 在 $\xi$ 的全部非正幂都是 $w_*$ 的多项式。故 $\bar X(t)$ 减去这个多项式趋于零。两者都是 $t$ 的多项式，只能恒等。再对归一化方程 $w_*^{-p}P(s w_*)=w_*^{-p}\bar X(t)$ 用隐函数定理，因 $s=1$ 的首式导数非零，得 $s\in\mathbb C[[\eta]]$。于是由 $\beta>Nq$，同样得 $\bar Y(t)\in\mathbb C[w_*]$。这与 G319b 的本原性和 $\deg\Phi=N>1$ 矛盾。

若 $q<p$，先取 $Q$。$\beta>Nq$ 保证同样得到 $\bar Y(t)\in\mathbb C[w_*]$。以这个多项式作右边解归一化 $Q$ 方程，得只含 $\eta$ 的解，原 $s$ 与之相差 $O(\xi^\beta)$。因 $\beta>Np$，$\bar X(t)$ 也在同一子环内。故 (2185) 在两种次序下都成立。
