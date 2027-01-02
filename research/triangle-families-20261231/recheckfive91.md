# 不必先判定常数向量是否在五列内

## G5963a　重新按六列消去

复核 [G5852](../cubic-minors-20261231/fivevectors90.md) 至 [G5859](../cubic-minors-20261231/sixindependent90.md)。设 $d=2e,\ e>1$，保留恒等式 $K_1$ 以及自由基，用 $L$ 消去
$$
          E^+=\langle 1,U,A_0,A_1,B_0,B_1\rangle .
$$
它的维数至多六。$H$ 取二次，$H(S')^2/R$ 在无穷端有界，$L$ 又消去常数，故 $L(K_1)$ 是趋零的多项式，必恒零。这条路径可省去 [G5854](../cubic-minors-20261231/constantrow90.md) 对常数列的讨论。

## G5963b　第三次比较能读出什么

记 $W=xU+ms,\ y=SR'/(RS'),\ p=R/S^2$。按自由基分别分解
$$
      W^2=D_0+sD_1,\qquad xW^2=C_0+sC_1+s^2 C_2 .
$$
由 [G5855](../cubic-minors-20261231/nextvectors90.md)，$xW$ 已在常向量空间，$C_2$ 是常数。按 $S^{-1}$ 展开 [G5853](../cubic-minors-20261231/vectorseries90.md) 的分式。[G5856](../cubic-minors-20261231/firstloss90.md)、[G5857](../cubic-minors-20261231/secondloss90.md) 已令前两层在 $L$ 下恒为零。再后面一层来自分母一次项，给
$$
              p^{-1}L\big(2y(1-my)xW+y^2 C_1\big).
$$
其在 $y=2$ 的值和对 $y$ 的导数都须为零。理由是对比 $R=a_2 S^2$ 的整倍数展开，首次变化次数 $v-2e-3e$ 不被 $e$ 整除。故 $L(xW)=0$。这样得到第七个向量 $xW$。下文把三次比较合在一起，并同时给出一般次数的范围。
