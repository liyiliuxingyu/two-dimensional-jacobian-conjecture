# 用恒定系数行检验所有目标

## G6859a　不对原式作重根分解

给 $w,z$ 权 $1,-\lambda$，$\lambda>0$。每个 $F$ 的最高权恰为 $n$，对应唯一的 $w^n$ 项，因为其总次数不超过 $n$。对 G6858 的展开，故有
$$
             \operatorname{wt} R=
         \max_{c_{ib}\ne0}\{i+nb-\lambda\operatorname{ord}_0 c_{ib}\}.
$$
假设 $R\ne0$ 且在全部提升上有界。若 $\operatorname{wt} R<n$，由 G6858b 得 $R(w,0)$ 为常数。若 $\operatorname{wt} R=n$，则
$$
                       R(w,0)=c+c' F(w,0)
$$
其中 $c,c'$ 为常数。因为 $c_{ib}(0)\ne0$ 时 $i+nb\le n$，并且 $b=0$ 时 $i=0$。

## G6859b　相邻的系数行也可使用

对非负整数 $j$，若 $i+nb>\operatorname{wt} R+\lambda j$，则 $z^{j+1}\mid c_{ib}$。于是
$$
 R\bmod z^{j+1}=
 \sum_{i+nb\le\operatorname{wt}R+\lambda j}
                w^i F^b c_{ib}\bmod z^{j+1}.
$$
这是截断后在商环中的等式。特别若 $R(w,0)=0$，因为 $F(w,0)$ 的 $w$ 次数为 $n$，按互异最高 $w$ 次比较，所有 $c_{ib}(0)$ 都是零。因此一阶行只需计算 $F(w,0)$ 和 $c'_{ib}(0)$。无需先求 $F_z(w,0)$。
