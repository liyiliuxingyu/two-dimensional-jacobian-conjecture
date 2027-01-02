# 一元良约化命题的范围

## G7570a　任意共同次数因子

以下暂时放宽 [G7569](bracketeq112.md)。取互素整数 $u>v>1$，整数 $e\ge1,b\ge0$，令
$$
           m=uv,\quad S=u+v,\quad \eta=(u-1)(v-1)=m-S+1 .
$$
设 $A,D\in\mathbb C[p]$ 首一，次数依次为 $eu,ev$，都在零点消失，而且满足
$$
             uAD'-vA'D=\gamma p^b,\quad \gamma\ne0 .
$$
实际必有 $b\ge1$。预期的首边对应 $e=3,b=1$。两个首项的导数系数彼此抵消，故 $b\le eS-2$。

记 $s_A=\operatorname{ord}_0 A,\ s_D=\operatorname{ord}_0 D$。所证命题另要求 $b+1\le S$ 或 $u s_D\ne v s_A$。在此范围内，对每个素数 $\ell>em$，存在一次共同的变量伸缩及剩余特征为 $\ell$ 的赋值环，使首一式的系数都在环中，伸缩后的右端常数为单位。

## G7570b　要控制的次数差

置 $P=D^u-A^v$，由于首一，有 $\deg P<em$。直接相减给
$$
                A P'-v A' P=\gamma p^b D^{u-1}.
$$
右侧不为零，故 $P\ne0$。若 $j=\deg P$，左边 $eu+j-1$ 次系数为 $(j-em)\operatorname{lc}(P)\ne0$。比较次数，
$$
           j=em-eS+b+1=e(\eta-1)+b+1 .
$$
由此在无穷远有差阶 $em-j=eS-b-1$。这项计算在特征零中进行，尚未约化。
