# 真分裂的缩放曲线与指定相位

## G6250a　保留节点的全部方向

取 $\mathcal N_\nu$ 中一个节点，沿 G6229、G6237 的整除计算，写
$$
             W_0=be z,\quad j_0=nz,\quad
            J=s W_0,\quad M=be(1+fs)/n .
$$
这里 $z$ 是正整数，$s\ge v$，尚不要求 $L>0$。G6237 中取得这些整数只须节点两侧的切口，不使用省项。因此 $\gcd(f,nz)=1$。

用 [G3012](../local-fibres-20261227/nodecurve56.md) 的缩放 $T=\varepsilon^{-W_0}$，选 $\varepsilon$ 使 $x_0=\varepsilon^{-ez}$。暂用 $t,\zeta$ 记该处的两个环面参数，首面曲线满足
$$
         (C_0\zeta^{W_0}t^{c_0}
                   \prod_{r=1}^v(t-\alpha_r)^{\mu_r})^p=1 .
$$
这里的 $\alpha_r$ 只表示不同非零根轨道值。$b$ 整除 $W_0,c_0,\mu_r$，见 [G3012](../local-fibres-20261227/nodecurve56.md)、[G3018](../local-fibres-20261227/nodeparameters56.md)。

## G6250b　只用一份前缀

故整条曲线先分成 $pb$ 批，分别用
$$
          \zeta^{ez}t^{c_0/b}\prod_r(t-\alpha_r)^{\mu_r/b}
                                      =C_*
$$
给出。$C_*$ 有 $pb$ 个选择。按 [G3015](../local-fibres-20261227/carry56.md)、[G3018](../local-fibres-20261227/nodeparameters56.md)，它们恰对应 $pb$ 个前缀。具体地，所有连通部分由 $\zeta$ 乘本原 $pW_0$ 次单位根传递置换，而两种分类都是该循环作用的满的 $pb$ 元循环商，纤维相同。以下取对应 $D_i$ 的那一批，允许其中仍有多个连通部分。
