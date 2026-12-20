# 四条方程如何给出实际的检验标准

## G148　补上正则条件后的反向构造

这一节不调用任何曲面分类和前卷排除。设 $P,Q,B,C_2,E$ 是复系数一元多项式，次数任意。用 [G147b](short10.md) 的两式定义 $X,Y$。要求 G147c 的四条恒等式成立且 $\alpha\ne0$。下列三个条件也必不可少：
$$
       E(0)=C_2(0)=\eta,\qquad B(0)=\delta+\eta C_2'(0).       \tag{148}
$$
这里所说的必要性针对 G147 中从原多项式图得到的短式。

**第一步。** 取独立变量 $T,z$，令
$$
 V=1/T,\qquad W=T^3z-\alpha T^4-\beta T^3-\delta T^2-\eta T .
$$
由 G147c 最后一式，$E'(0)=0$。代入后 $Y$ 唯一可能的负次项为 $(E(0)-\eta)/T$。$X$ 的全部负次项为
$$
     \frac{C_2(0)-\eta}{T^2}+
       \frac{B(0)-\eta C_2'(0)-\delta}{T}.
$$
因此 (148) 正是 $X,Y$ 成为 $T,z$ 的多项式的充要条件。此时由四条恒等式及 $dV\wedge dW=-T\,dT\wedge dz$ 得
$$
           dX\wedge dY=Vz\,dV\wedge dW=-z\,dT\wedge dz .
$$

**第二步。** 在变量 $s,u$ 中显式取
$$
\begin{aligned}
   z&=s^{-1},\qquad T=f(s)+s^3u,\\
   f(s)&=\frac{s^{-1}-\beta}{\alpha}-\delta s-(\beta\delta+\alpha\eta)s^2 .
\end{aligned}
$$
第一步已保证结果在 $\mathbb C[s,s^{-1},u]$ 中。在 $\mathbb C[u]((s))$ 中有
$$
  V=\alpha s+\alpha\beta s^2+O(s^3),\qquad
  W=T^3(z-\alpha T-\beta-\delta V-\eta V^2)=O(1).
$$
后一式的括号内直至二次的各项逐一抵消。因此从短式读出结果又属于 $\mathbb C[u][[s]]$。两环的交正是 $\mathbb C[s,u]$，从而严格保证多项式性。两步的微分关系给
$$
                  dX\wedge dY=-ds\wedge du.
$$

**第三步。** 令正实数 $s$ 趋于无穷，取 $u=(T_0-f(s))/s^3$，其中 $T_0$ 为任一固定常数。则原像无界，像趋于第一步多项式在 $(T,z)=(T_0,0)$ 的值。若有多项式逆，由其连续性原像必收敛，矛盾。

所以任一满足上述全部条件的解都给出二维雅可比猜想的反例。此结论只是构造准则。尚未找到这样的多项式，且并未证明每个潜在反例都能化为此形。
