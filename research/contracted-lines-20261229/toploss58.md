# 从共同根的数目得到导数次数下界

## G3241a　每个共同根对应整条纤维

记 $\mathcal P$ 为 $A,C$ 的共同根集，$\mathcal Q$ 为 $A,B$ 的共同根集。令
$$
       z=|\mathcal P|+|\mathcal Q|,\qquad
       r_* = n-\sum_{\lambda\in\mathcal P\cup\mathcal Q}r_\lambda ,
$$
其中 $r_\lambda$ 是 $A$ 的重数，$r_*$ 为其余重数总和。对 $\lambda\in\mathcal P$，令 $P_\lambda$ 为 $L_\lambda(U,V)$ 的全部素因子各取一次的乘积。写 $p_\lambda=\deg P_\lambda$。由 G3239–3240，
$$
        L_\lambda(U,V)=c_\lambda P_\lambda^{t_\lambda},
        \qquad t_\lambda=u/k_\lambda,\qquad
                        p_\lambda=d/t_\lambda .
$$
在 $\mathcal Q$ 上同样定义 $Q_\lambda,q_\lambda$，$t_\lambda=v/k_\lambda$。统一写 $d_\lambda=d/t_\lambda$。记剩余的 $P,Q$ 分量各取一次的总次数为 $c_*$，于是
$$
                 p+q=c_*+\sum d_\lambda\le c_*+zd .
$$
从此处开始 $c_*$ 是次数，和 (3239a) 的非零常数无关。

## G3241b　精确扣除共同根

定义 $K=m+(n-2)d-\deg S$。若 $c$ 为剩余分量的接触阶乘相应次数的总和，则 $c\ge c_*$。在剩余 $P$ 分量，$\nu(S)=a-t$，在剩余 $Q$ 分量，$\nu(S)=b-t$，见 G3238。一个 $\mathcal P$ 点对 $m-\deg S$ 贡献
$$
      a p_\lambda-(k_\lambda-1)d
            =(1-r_\lambda)d+e_\lambda p_\lambda .
$$
$\mathcal Q$ 点同理。故有精确公式
$$
        K=(z+r_*-2)d+c+\sum e_\lambda d_\lambda .            \tag{3241}
$$
特别 $z\ge2$ 时 $K\ge0$。
