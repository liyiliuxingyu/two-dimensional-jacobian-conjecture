# 四个有理原像与一个修正算子

## G7413a　按特征投影

在任一 $c\in I$，$h/N$ 有单零，故 $\theta^k=h/N$ 的扩张次数为 $k$。微分与 $\theta\mapsto\zeta\theta$ 的循环作用交换。在 [G7412](mixedform110.md) 的各个原函数上取对应的特征分量，得到原函数
$$
 \begin{array}{c|c}
       j&\text{原函数}\\ \hline
       0 & U_0\theta/h^2\\
       k & U_k\theta/h^3\\
       k+1 & U_+/h^3\\
       2 & U_2\theta^{-1}/h^2
 \end{array}
$$
其中全部 $U$ 属于 $\mathbb C(x)$。第三项的原函数仅确定到一个常数，另外三项取非平凡特征后没有常数自由度。尚未对 $U$ 的有限极点下结论。

## G7413b　直接求导核对符号

令 $b=2-1/k$，定义
$$
          \mathcal D_s(U)=hU'-s H U-\frac h k\frac{N'}{N}U .
$$
因 $\theta'/\theta=(H/h-N'/N)/k$，有
$$
 \begin{aligned}
   \mathcal D_b(U_0)&=1,&\mathcal D_{b+1}(U_k)&=N a_k,\\
      hU_+'-3H U_+&=N a_{k+1},\\
   hU_2'-(2+1/k)H U_2+\frac h k\frac{N'}N U_2&=a_2 .
 \end{aligned}
$$
最后一式的修正项是正号。两个相邻指标右边都要乘 $N$，因为 $\theta^{-k}=N/h$。这两个因子后面会在根值比中相消。
