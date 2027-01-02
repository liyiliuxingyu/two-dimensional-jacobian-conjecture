# 从第五项反查至第二项

## G7350a　归一化幂和的公式

将 [G7330](inversechange109.md) 的对数式代入 [G7349](inversevalues109.md)，得到
$$
  a_j=-\frac1{j-1}[z^j]\exp\left(-(j-1)\sum_{i\ge2} P_i z^i/i\right).
$$
故前四个非平凡幂和满足
$$
 \begin{aligned}
      P_2&=2a_2,\qquad P_3=3a_3,\\
      P_4&=4a_4+6a_2^2,\qquad
      P_5=5a_5+\tfrac{10}3 P_2P_3 .
 \end{aligned}
$$
第四次在指数展开中取两个二次项，系数带 $1/2$。第五次取二次和三次各一项，两种顺序相加抵消这个 $1/2$。所有式子都在多项式环内成立，可以先求导。

## G7350b　两个独立取值检验

[G7349](inversevalues109.md) 依次给
$$
       (\alpha_2,\alpha_3,\alpha_4,\alpha_5)
               =(4,-56/3,90,-1288/3).
$$
而由 [G7329](othermean109.md) 的两个极限，$P_j(c)=(8+(-8)^j)\lambda_c^j/9$。前四个非平凡倍数应为
$$
                        8,\quad-56,\quad456,\quad-3640 .
$$
特别 $4\cdot90+6\cdot4^2=456$。以下将比较在根处的一阶导数，彼时不得将右边只在根处成立的取值公式直接求导。必须先选择与 [G7330](inversechange109.md) 相容的多项式提升。
