# 第三行剩余参数的两种写法

## G6871a　中心首项的权

令 $\theta=k/p$，用 $\rho=-\lambda$ 记面积等式的权。由 G6870，$E(-\lambda)=e-D\lambda=\theta$，且面积要求 $S\theta=2e-\lambda$。所以
$$
      \theta=\frac{e(2e+3)}{DS-1},\qquad
                        \lambda=\frac{e-\theta}{D} .
$$
此处 $P,Q$ 在权 $1,-\lambda$ 下最高权分别为 $k,q\theta$。由 [G6813](../rotating-centers-20270101/innercount102.md)，中心组一般横值的 $pD$ 条根全部为 $O(w^{-\lambda})$。另有 $e$ 个简单方向，各自的 $p$ 条根由 G6864 给出。关于 $z$ 的次数 $pB$ 正好用尽。

## G6871b　把同余先代入

写
$$
     p=e u,\qquad 2q=e v+1,\qquad M=2u+v,\qquad
                  u,v\ge1,\quad v\text{ 为奇数}.
$$
则
$$
  \theta=\frac{2(2e+3)}{DM+1},\qquad
  \lambda=\frac{eM-3}{DM+1},\qquad
  c=e(1-\lambda)=\theta+2\lambda
               =\frac{2e(M+2)}{DM+1}.
$$
这里 $c$ 仅是一个权值，与有限底值无关。$\lambda$ 随 $M$ 递增且 $M\ge3$，所以 $\lambda\ge(3e-3)/(3e+7)>1/e$。最后一式在 $e=3$ 也成立。特别 $2e\lambda>2$。相反 $e\lambda<e<D$，因此不能套用 G6862b 的充分条件。
