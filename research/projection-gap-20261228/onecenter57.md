# 每一个正方向都强制同一个线性式消失

## G3112a　不论重数如何只能有一条正方向

取 G3111 的坐标和任意正方向中心 $\alpha$。令 $\tau=\alpha$，则 $T=\alpha+\beta x$ 在终式自由尺度 $T=\alpha+x^{r/p}w$ 内，且 $w=\beta x^{q/p}\to0$。G3050、G3053b 给出
$$
        \lim_{s\to\infty} s^{-1}U(s,\alpha)=H_i(0)\ne0,\qquad
            V(s,\alpha)=O(s^{q/p}).
$$
只用到首多项式及一阶严格不等式 $q/p<1$，所以在这里毋须假定开根多项式的终式首项是单项式。

由 G3111a 的多项式性，
$$
          U(s,\alpha)=u_0+c_1s,\qquad
          V(s,\alpha)=v_0,\qquad c_1=H_i(0)\ne0 .
$$
于是 $D_1(\alpha)=0$。而 G3111b 表明 $D_1$ 是非零的一次以下多项式。至少有一条正方向，且各中心互不相同，故
$$
                              \boxed{t=1 .}                    \tag{3112}
$$
这也重证 G3110，因为当 $d=2$ 时 $n\le t,\ n\ge1$。本节未对 $d$ 作此限定。

## G3112b　切向再读一项

在 $\tau=\alpha$ 有 $V_s=0,\ U_s=c_1$，所以
$$
        V_\tau(s,\alpha)=-s/c_1,\qquad
        V-v_0=s(\tau-\alpha)\big(-1/c_1+
                              s(\tau-\alpha)E(s,\tau)\big)
$$
其中 $E$ 为多项式。最后的二次整除先用 $V(s,\alpha),V_\tau(s,\alpha)$，再用 $s^0,s^1$ 的系数已全部给定。若把 $\tau=\alpha$ 直接看作原平面上的完整直线，会漏掉 $s=0$ 这一点。
