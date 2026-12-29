# 容许任意一元因子的目标函数

## G3510a　加权齐次条件

取任意整数 $a,b,u,v$ 满足 $av-bu\ne0$，任意 $\phi\in\mathbb C(t)^*$，置
$$
               T=s^a z^b\phi(s^u z^v),\qquad
               D=v s\,\partial_s-u z\,\partial_z .
$$
有 $D T=(av-bu)T$。把 $T=F/G$ 写成互素多项式的比。由
$$
           (D F)G-F(D G)=(av-bu)FG
$$
知 $F\mid DF,\ G\mid DG$。$D$ 不增加总次数，故
$$
         DF=rF,\quad DG=tG,\quad r-t=av-bu\ne0 .
$$
对任意 $c\ne0$，$D(F-cG)=r(F-cG)+c(r-t)G$。因此若 $F-cG$ 有重因子，该因子必整除 $G$，与互素性冲突。此论证也覆盖坐标轴、负指数及 $\phi$ 的多重零极点。

## G3510b　排除相关的两个非常数行

若 $F,G$ 都非常数而代数相关，则
$$
             d\log F\wedge d\log G=0 .
$$
用 $D$ 收缩，得 $r\,d\log G=t\,d\log F$。权 $r,t$ 是整数，因为可以读任一非零单项式的权。于是 $G^r/F^t$ 为非零常数。在两者各取一个素因子，互素性迫使 $r=t=0$，矛盾。

所以 G3508 两条件同时满足。更一般地，证明只用到 $T$ 对一个整数对角权导子有非零权。没有要求 $\phi$ 的分子分母次数，也未限制 $P,Q$ 的次数比。
