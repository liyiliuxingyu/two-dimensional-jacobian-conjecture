# 三元支撑的头两个矩

## G3696a　用一个标号返回中间曲面

置
$$
      P_j=g^{-1}\sum_{|S\cap T'|=j} A_S\cdot A_{T'},\qquad
      M_1=\sum jP_j,\qquad M_2=\sum j(3-j)P_j .
$$
$T'$ 在此为三元集。$P_0+\cdots+P_3=b$。对每个标号 $i$，记相应投影为 $\pi_i:W\to\bar Z$。有
$$
                 \sum_{S\ni i} A_S=3\pi_i^*\bar T .
$$
在每条素曲线的一般点，$i$ 落在支撑中恰好表示投到三重分歧轴，且上层到该轴横向无分歧。平方求和，用投影次数 $g/n$ 得
$$
                M_1=9\bar T^2\ge3((p+q+1)k-2).
$$

## G3696b　第二个矩只计交叉

对不同标号 $i,j$ 记有效除子
$$
             B_{ij}=\tfrac13\sum_{T'\ni i,\ j\notin T'} A_{T'} .
$$
若 $i,j\in S$，它与 $A_S$ 无公共分量，且
$$
                 M_2=\frac3g\sum_S A_S\cdot
                           \sum_{i\ne j\in S}B_{ij} .       \tag{3696}
$$
因为出现次数为 $|S\cap T'|\cdot|S\setminus T'|$。由 G3691，在无穷端上每个正规局部部分只见一个三元支撑，故这里的交数全部在有限处。下面对一条 $A_S$ 的局部支计算时，$i,j$ 只在该 $S$ 中取。
