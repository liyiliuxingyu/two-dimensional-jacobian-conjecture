# 全部源点的增量与原曲线的亏格

## G5321a　求和消去本原参数的选择

按 [G5098](../outer-cycles-20261230/globaldisc81.md) 记 $\deg\Lambda_i$ 为各本支轴点的 $\lambda_{e_a-1}$ 之和。在每个目标点，各 $D$ 加起来为 $M$。固定一条轴及目标一个本原参数，各 $k$ 加起来为 $f_a$。每一对不同支的交数在各自的 $c_A$ 中都被计入，故 $\sum c_A=2\delta(\Gamma_i)$。由 G5320 得
$$
  \boxed{\delta(Z_i)-\delta_i=
                (M-2S_i)\delta(\Gamma_i)+\deg\Lambda_i.}
$$
若 $2S_i>M$，非负性给出 $\deg\Lambda_i\ge(2S_i-M)\delta(\Gamma_i)$。这个不等式无需指定每个分量的次数。

## G5321b　消去厚轴的局部长度

记 $h_i$ 为 $Z_i$ 的全局不可约分量数，$b_i$ 为完备正规化上的无穷点总数，$g_i$ 为各分量亏格之和。$I_{ir}$ 表示两不同像曲线的仿射交数。由 [G5099](../outer-cycles-20261230/genuscost81.md) 与 [G5037](../ramification-traces-20261230/discsquare80.md)，
$$
 \begin{aligned}
  2g_i+2\delta_i+2\deg\Lambda_i
      ={}&2h_i-l_i-b_i+2\omega_i\delta(\Gamma_i)\\
       &+ F_i-|A_i|+\sum_{r\ne i}\omega_r I_{ir}.
 \end{aligned}
$$
故
$$
 \boxed{\begin{aligned}
   2g_i+2\delta(Z_i)
    ={}&2h_i-l_i-b_i+2(l_i-F_i)\delta(\Gamma_i)\\
       &+F_i-|A_i|+\sum_{r\ne i}\omega_r I_{ir}.
 \end{aligned}}
$$
原曲线允许经过循环商点。式中的 $\delta(Z_i)$ 包括不同普通分量在仿射部分相遇的全部余长。
