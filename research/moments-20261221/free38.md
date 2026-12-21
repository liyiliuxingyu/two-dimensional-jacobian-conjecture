# 参数曲线的全部有限系数

## G1146a　唯一的线性限制

在 G1145b 取
$$
           A[v^{D-1}]f+B[v^{D-1}]g=0                         \tag{1146}
$$
以中心化首式。$P_{n-1}=0$，故对 $D=1$ 也成立。参数集 $\mathcal A_D$ 就是 $s\ne0$ 及满足 (1146) 的 $2D$ 个低次系数。G1145 给出态射
$$
       \iota_D:\mathcal A_D\longrightarrow\mathcal W_D,
                        \qquad U=P(X,Y),\quad V=Q(X,Y) .
$$
确实 $N>2D$，所以 $V$ 正是规定的多项式部分。还可直接给出这 $2D$ 个自由矩的全部取值
$$
    H_*(U^{1/n})-V=
        -\frac{K}{a-b}s^{-\delta} f^{1-a}g^{1-b}
                                             +O(v^{-N}).       \tag{1146a}
$$
因为 $P/(X^aY^b)=1+O(v^{-2D})$。特别 $\sigma_D=-K s^{-\delta}/(a-b)$。自由矩在这个分量上的限制只涉及顶点、雅可比常数和两条参数多项式。

## G1146b　微分没有核

若参数变化给出 $\dot U=0$，由于 $V$ 由 $U$ 多项式给出，也有 $\dot V=0$。将原 Keller 对的可逆微分矩阵代入 $X,Y$，得到 $\dot X=\dot Y=0$。由首系数先知 $\dot s=0$，再知其余变化全零。同一矩阵还给出理想等式
$$
            (U_v,V_v)=(X_v,Y_v)=(f',g')\quad\text{于 }\mathbb C[v] .
$$
故 $g_D\le D-1$，等号在 $f=g=v^D$ 时确可出现。
