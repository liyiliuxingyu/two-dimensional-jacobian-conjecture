# 重新固定一个分裂节点

## G3729a　入口及截断

记 $S=p+q$。从[G3715](../intermediate-orbits-20261229/rationaltree63.md)的根 $c_0$ 起，在正路径的当前截断写
$$
         t-c_0=r^d,\qquad
         (t-c_0)v=P(r)+w,\qquad
         dU\wedge dV=d\,\frac{dr}{r}\wedge dw .
$$
$P$ 是仅含负幂的有限 Laurent 多项式，$d$ 为正整数，$\gcd(d,\operatorname{supp}P)=1$。空截断取 $d=1$。右端单独的 $d$ 表示整数。当前状态为 $(M,J)$，二数为正。沿开段 $w\asymp r^{-D}$，两个首项为 $r^J w^M$ 的 $p,q$ 次幂乘常数。

按[G3716](../intermediate-orbits-20261229/spliteq63.md)递减 $D$。单根平移并入 $P$。在真分裂 $D=j/f$，有
$$
       j,f>0,\quad\gcd(j,f)=1,\quad W=jM-fJ>0,\quad SW>j .
$$
若 $r=s^{-f},w=s^j Z_0$，两首式为 $s^W H(Z_0)$ 的相应幂乘常数，其中
$$
        H(Z_0)=Z_0^L\prod_{i=1}^a(Z_0^f-\alpha_i)^{m_i},
              \qquad M=L+f\sum_i m_i .
$$
这里 $a$ 暂指非零轨道数，$\alpha_i$ 互异且非零。

## G3729b　后继

记 $J_z=J-j\sum m_i$，$J_i=jm_i-W$。零方向 $L>0$ 时有 $fJ_z=jL-W$，$L=0$ 时仍保留辅助量 $J_z=-W/f$。后者要求 $f>1$。由[G3717](../intermediate-orbits-20261229/splitode63.md)及[G3718](../intermediate-orbits-20261229/nextintegers63.md)，
$$
         J=\sigma W,\qquad \sigma\in\mathbb Z,\quad
           \sigma\ge a\ge1,\qquad J_z+\sum_i J_i=(\sigma-a)W .
$$
各个实际后继的第二数均非零。三片情形由[G3720](../intermediate-orbits-20261229/justoneterminal63.md)恰有一个正后继，以下记为 $(m,R)$。
