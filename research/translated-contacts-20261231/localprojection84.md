# 从局部次数到投影的超额

## G5331a　同一个参数对上可能有多个点

在有限点 $Q$，写 $a=a_u,b=a_v,m=m_u,n=m_v$。取参数令局部方程为 $U^a=V^b$。全部 $\gcd(a,b)$ 个正规化支的 $l$ 都为 $\operatorname{lcm}(a,b)$，但若是对应点要按 G5329b 扣一支。记
$$
  T=l\left(\frac{a-m}{a}+\frac{b-n}{b}\right),\quad
  V_0=l\frac{(a-m)(b-n)}{ab},\quad
  W=l\frac{mn}{ab}=l-T+V_0 .
$$
原高度减去各自的常数后，在 $Q$ 的阶至少为 $lm/a,ln/b$，故 $q\ge l\min(m/a,n/b)\ge W$。

在非对应的参数对上，这些量对所有局部支求和，$W$ 给 $mn$，$V_0$ 给 $A_uA_v$，$q$ 给两支沿第二坐标平移到同一点后的交数 $I^\dagger_{uv}$。最后一项可先将 $U^a-V^b$ 的约化环正规化再计高度差的阶，有限余长商上核和余核等长。此环上取高度差的商长等于像支交数，因为两解析支的本原参数正规化增大有限余长。具体可先对一张盘按另一支的首一方程作范数，所得阶就是交数。

## G5331b　全分量计算

记 $r_u,r_v$ 为 $C$ 到两个参数源的次数。由投影，$\sum T=r_uP_i+r_vP_j$，因为第一投影到参数点 $u$ 的局部次数为 $l/a$。于是 G5330 改写为
$$
 \sum_{\mathrm{fin},\,H=0}W
      =D-r_uP_i-r_vP_j+\sum_{\mathrm{fin}}V_0
                     +\eta+\sum_{\mathrm{fin},\,H\ne0}(q-W).
$$
这就独立得到 [G5112](../outer-cycles-20261230/logdiff81.md) 的逐分量公式，适用于所有保留的分量。
