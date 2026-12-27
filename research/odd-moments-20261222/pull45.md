# 消去变化的分母

## G1684a　用最后一个因子抵消

置 $E_v=v\partial_v$，并记
$$
 W=1-\frac{E_v\mathcal C}{c\mathcal C},
                   \qquad \mathcal D=W^{-1}E_v .
$$
将 (1683) 拉回 $v$，因 $E_v y=yW$，$E_y$ 变成 $\mathcal D$。又有
$$
 y^i G^{\beta_i}=v^i\mathcal C^{-1-2i},\qquad
 \left(2i+1-\frac{\mathcal D}c\right)
      (v^i\mathcal C^{-1-2i})
 =\frac{\beta_i}{W}\,v^i\mathcal C^{-1-2i}.
$$
第二式两侧同乘 $W$ 即得。余下的因子在整个商上作用，不能把 $W^{-1}$ 移到乘积之外。于是
$$
 1-\mathcal C^{-1}=\sum_{i=1}^N\frac{\mu_i}{(2i+1)!}
   \prod_{\ell=2}^{2i}(\ell-\mathcal D/c)
          \left(\frac{v^i\mathcal C^{-1-2i}}{W}\right)
                       \pmod {v^{N+1}}.                        \tag{1684}
$$
这一特征零恒等式不再带有 $\beta_i$ 的分母，尤其包含原来不能直接相除的次数 $c$。

## G1684b　先伸缩再取剩余类

任选 $\lambda\ne0$，令
$$
 v=c^2\lambda t,\qquad\mathcal C(v)=1+cF(t),\qquad
 E=t\partial_t,\quad H=(1-EF/(1+cF))^{-1}.
$$
(1684) 每项含 $2i-1$ 个算子。除以 $c$ 后恰好得到
$$
 \frac{F}{1+cF}=\sum_{i=1}^N b_i
    \prod_{\ell=2}^{2i}(\ell c-HE)
                \big(t^iH(1+cF)^{-1-2i}\big),\quad
       b_i=\frac{\lambda^i\mu_i}{(2i+1)!}.                     \tag{1684a}
$$
以下此式均只取到 $t^N$。$HE$ 表示先求 Euler 导数再乘 $H$。右侧第 $j$ 次只用 $F$ 到第 $j-1$ 次，因 $E$ 不降次数。左侧第 $j$ 次是 $[t^j]F$ 加更低项的整系数式。故 $F(0)=0$ 时逐阶唯一，而且每个系数是 $c,b_1,\ldots,b_j$ 的整系数多项式。给 $b_i$ 权 $i$、$c$ 权零，该多项式齐次，权为 $j$。这由相乘、取常数项为一的逆及作用 $E$ 逐项归纳得到。
