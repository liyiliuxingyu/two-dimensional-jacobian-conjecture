# 第一边各根位置的一道联合限制

## G3091a　插值条件

仍取 $d=2$。固定一个高重根，省去下标 $c$。令 $S,N$ 分别为正根、负根的首一无重多项式，原线的零根计入 $N$。记 $t=\deg S,\ n=\deg N$。令 $G$ 实现 G3090b 的向量，记
$$
 \begin{aligned}
 Z(c+X,T/X^3)&=X^{-3}(\sigma S^5N+O(X)),\\
 G(c+X,T/X^3)&=X^{-2}(S^3N P_*+O(X)).
 \end{aligned}
$$
第一式可在一般 $T$ 处用 G276c，盘外误差严格低于第一边的极阶。第二式由 G3086，且
$$
        \deg P_*\le(t-n)/3,\qquad P_*(\alpha)\ne0\quad(S(\alpha)=0).
$$
对正根 $\alpha$，由准确首项比较，
$$
        \gamma_i=\sigma S'(\alpha)^5 N(\alpha),\qquad
        a_i\gamma_i^h=S'(\alpha)^3 N(\alpha) P_*(\alpha) .
$$
没有把各组之间的任意平移强制设为相同。

## G3091b　消去归一化因子

将上式放入 (3090)，用 $p+q=7h-4$ 得
$$
       S'(\alpha)N(\alpha)^3 P_*(\alpha)^7\,
                  \theta_i P_5(\theta_i)=-\sigma^4/c .
                                                               \tag{3091}
$$
这里右侧的 $c$ 为 G3089 的首系数，和所固定的底值无关。每一处 $\theta_i$ 可以分别取三次方程的根，但左侧的低次多项式 $P_*$ 必须共用。此必要条件以实际位置为输入，比只列两种重数的数目多用了一层兼容性。
