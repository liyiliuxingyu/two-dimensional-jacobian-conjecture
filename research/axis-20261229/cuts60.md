# 两条割线上的实部公式

## G3399a　参数可以在整个开区间取值

固定 $0<\phi<\pi/2$，$t=\sin\phi$，$0<\nu<1$。对 $k>0$ 定义
$$
 \begin{aligned}
   A(s)&=\cos\phi\,\sinh s-i\sin\phi\,(\cosh s-1),\\
   I_\nu(k)&=\int_0^\infty e^{-ks}A(s)^{-\nu}\,ds .
 \end{aligned}
$$
取实部为正的右半平面上的主支。$s$ 在零点时被积式为 $O(s^{-\nu})$，无穷处为 $O(e^{-(k+\nu)s})$。对于 $j\ge0$，
$$
  P_j^\nu(t)=
   \frac{2^{1-\nu}\sin(\pi\nu)}{\pi}
    \mathop{\rm Re}\big(e^{-ij\pi/2+i(j+\nu)\phi}I_\nu(j+\nu)\big).
                                                               \tag{3399}
$$
这里指数中的 $i$ 表示虚数单位。

## G3399b　逐条确定方向和复幂

令 $\theta=\pi/2-\phi$。取 $N^{-\nu}$ 为 $(1-u e^{-i\theta})^{-\nu}(1-u e^{i\theta})^{-\nu}$ 的乘积。两个因子从一开始取主支，对应从 $e^{\pm i\theta}$ 径向向外的割线。对 $N^{-\nu}du/u^{j+1}$ 把小圆积分扩张到割线两侧。外圆贡献为 $O(L^{-2\nu-j})$，根旁小弧贡献为 $O(\epsilon^{1-\nu})$，都趋于零。

上方射线上置 $u=r e^{i\theta}$。向外行走的一侧辐角稍大，第一因子的边值含 $e^{i\pi\nu}$，返回时含 $e^{-i\pi\nu}$。故差为 $2i\sin(\pi\nu)$ 乘 $(r-1)^{-\nu}$。下方贡献在除以 $2\pi i$ 后与上方共轭。最后用 $r=e^s$ 和
$$
      (r-1)(1+r e^{-2i\phi})=2r e^{-i\phi} A(s) .
$$
$A(s)$ 的辐角在 $(-\phi,0)$ 内，右端总辐角仍大于 $-\pi$，所以分开复幂时没有附加因子。这就得到 (3399)。
