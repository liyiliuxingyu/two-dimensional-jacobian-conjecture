# 无穷处总缺额与公因子

## G978a　把有限贡献全部减掉

由两导数的次数 $N-1,N'-1$，无穷图中的结式满足
$$
 \begin{aligned}
   \Delta
      &:=\operatorname{ord}_{s=0}
                  \operatorname{Res}_v(\mathcal U_v,\mathcal V_v)\\
      &=h(N-1)(N'-1)-\deg_t\mathcal R\\
      &=D-e-1 .
 \end{aligned}                                                 \tag{978}
$$
第一步可把 $\Phi_z$ 的每个根乘 $s^h$，在该根上读出的 $\Psi_z$ 则乘 $s^{h(N'-1)}$ 和单位。第二步代入 (977) 与 $M=uh$，用 $u\delta=1+r/d$ 得
$$
    \Delta/h=pqk-S-u-(qk-1)(pk-1)r/d .
$$
由 $d=uL+kr,\ SL=(c-1)d-\tau,\ u\tau=d+r$，上式为 $pq k uL/d-k$，如所求。

## G978b　逐根限制

置 $g=\deg\gcd(P',Q')$。有
$$
                      \boxed{\qquad (e-1)g\ \ge\ D-e-1 .\qquad} \tag{978a}
$$
先固定 $v_0$，取两导数在此的零阶 $a,b$。恰有 $a$ 个 $\mathcal U_v$ 的根趋于此点，包括重数。沿每一根由 (976) 得 $\operatorname{ord}_s\mathcal V_v\le e-1$，因为 $\mathcal U_s$ 正则。反过来以 $\mathcal V_v$ 的 $b$ 个根作同样考虑。两种计算在此处都只是把所有趋向 $v_0$ 的异列根差的阶相加，故贡献至多 $(e-1)\min(a,b)$。对所有点求和即得。这里不能只数不同的临界点。
