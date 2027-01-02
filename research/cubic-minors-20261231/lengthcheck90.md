# 导子次数与一个逆命题的反例

## G5811a　两段余长相同

设 $\delta=\dim_{\mathbb C}(B/R)$。由 G5809，$\Phi_X B^\vee=(R:B)$ 且 $\Phi_X R^\vee=R$。于是
$$
        \dim_{\mathbb C}R/(R:B)=\dim_{\mathbb C}R^\vee/B^\vee=\delta .
$$
最后一式在主理想整环 $A$ 上把 $R\subset B$ 对角化即可，每个非零对角元在对偶商仍给同样的长度。故 $B/(R:B)$ 的维数为 $2\delta$，即
$$
                 \deg_u\Phi_X=2\delta+m-1 .
$$
这是 [G5482](../extra-meridians-20261231/selflevels85.md) 使用的极曲线次数的另一条代数推导。$T$ 是投影坐标，$X$ 为取偏导的另一坐标。

## G5811b　整除并不反推分歧因子

取 $T=u^5,\ x=u^2$，首一方程为 $\Phi=X^5-T^2$。令 $h=1$，有
$$
           \Phi_T^2=4T^2=\tfrac45 X\Phi_X-4\Phi .
$$
然而 $T'=5u^4$ 不整除 $(x')^2=4u^2$。该商 $\Phi_T^2/\Phi_X=4x/5$ 属于 $R$ 而不在 $u^4 B$，后者恰为导子。由此排除 G5810b 的逆命题。这里构造的是曲线例子，与二维 Keller 反例无关。
