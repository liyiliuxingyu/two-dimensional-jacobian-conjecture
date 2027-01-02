# 交长损失的次模性

## G2031a　增大一个被删集合

令 $E,F,H$ 两两不交。把 $A'$ 中在 $F$ 上消失的函数乘 $U_H$，得到在 $F\cup H$ 上消失的函数。因此
$$
           U_H J_{E|F}\subset J_{E|F\cup H}\subset J_{E|F}.
$$
首尾的长度差等于 $I(E,H)$，仍由 $U_H$ 在 $L_E$ 上的行列式给出。故
$$
       0\le\tau(E,F\cup H)-\tau(E,F)\le I(E,H).
$$
利用 $I(E,F\cup H)=I(E,F)+I(E,H)$，知道 (2030) 的右侧随 $F$ 增大不减。

## G2031b　两个交叠的块

在上一节取 $E=X\setminus Y,\ F=X\cap Y,\ H=Y\setminus X$。由增量单调性得
$$
 \begin{gathered}
       \rho(X)+\rho(Y)\le\rho(X\cup Y)+\rho(X\cap Y),\\
       \boxed{\quad L(X)+L(Y)\ge L(X\cup Y)+L(X\cap Y).\quad} \tag{2031}
 \end{gathered}
$$
第二行因为 $d_i(E)$ 对不交并可加。所以 $L$ 是对称次模函数。仅以单支挠长相加会忽略成对的损失。对于任一固定的全局分量分配，取它在每个局部点选中的全部因子，再逐点相加，此不等式仍成立。这里要求各个局部点的选择来自同一个分组，不能分别重排同一分量的支。

若 $X,Y$ 不交，等号当且仅当 $I(X,Y)=\tau(X,Y)$，即 $J_{X|Y}=U_Y R_X$。只有当它们是完整两块时，G2027 才直接给出相应的平坦性判据。
