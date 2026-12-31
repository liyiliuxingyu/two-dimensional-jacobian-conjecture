# 任意次数的一元输入

## G5205a　判据的全部假设

不再固定 $j=2$。设 $K$ 是特征零域，$c\in K^\times$。取 $C,H,P,Z\in K[w]$ 满足
$$
      H(0)=1,\qquad CH+3wC'H-2wCH'=1 .
$$
置 $A=wC,\ h=wH$。本组的 $P$ 等于 [G4958](../shift-relations-20261230/centernormal79.md) 的 $R/2$，与 G5184 的 $C^2p$ 区分。依次计算
$$
\begin{aligned}
 D&=w^2(2C'P-CP'),\qquad r=w\{2(H-2wH')P+3wHP'\},\\
 E&=4D'r-2Dr'-4,\\
 B_3&=2\{2wCZ'-(C+3wC')Z+CE\},\\
 k&=2w(HZ'-H'Z)+HE,\\
 W&=3(Dk'-D'k)+rB_3'.
\end{aligned}
$$
只再要求两个条件
$$
                  A\mid W,\qquad AkB_3'+2DW=48cA . \tag{5205}
$$

## G5205b　结论及反向范围

若这样的输入存在，则有 $K[t,y]$ 上行列式为 $32$ 且任何多项式都不能从两个输出恢复 $t$ 的映射。取 $K=\mathbb C$ 即得反例的充分条件。反过来，[G4956](../shift-relations-20261230/quadraticagain79.md) 中已经归一的二次、三次模型必能给出这种输入。前一方向不依赖几何分类、次数界或有限搜索。

这把 [G4768](../adjacent-coefficients-20261230/criterion77.md) 的构造扩到不要求 $A=w$ 的情形。还没有找到任何满足全部条件的输入，也没有证明一般潜在反例都在此模型内。
