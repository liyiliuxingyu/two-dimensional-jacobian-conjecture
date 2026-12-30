# 对两种二次坐标同时应用

## G5117a　先不计算导子

取 [G4956](../shift-relations-20261230/quadraticagain79.md) 的曲面模型。沿 [G4973](../shift-relations-20261230/gluing79.md) 的临界线用 $b$ 参数，第一投影 $f=V^\circ$，另一坐标 $g=U^\circ$。由 [G4972](../shift-relations-20261230/primitive79.md) 参数本原。由 [G5015](../ramification-traces-20261230/stationary80.md) 或 [G5044](../ramification-traces-20261230/euleragain80.md) 记总驻点阶 $K=d-3$，其中 $d$ 是曲面有限映射的次数。代入 G5114，
$$
      \sum_y M_y(M_y-1)
         = T+2\sum_x\binom{A(x)}2+2E,\qquad
              T=(n-1)(2K-n+2).
$$
该式已经不依赖 [G5045](../ramification-traces-20261230/deltatotal80.md) 或 [G5074](../ramification-traces-20261230/conductorends80.md) 的特殊共轭展开。仅用本原性、投影次数和总驻点阶。

## G5117b　代入两个参数表

- 一次分支 $A=w$，$q=\deg B$。有 $n=8q+4,\ d=6q+3$，故 $T=32q^2-4q-6$。
- 偶次分支 $\deg A=2j$，按 [G5061](../ramification-traces-20261230/evensetup80.md) 取 $z=\deg_\infty B,\ s=j+z$。有 $n=8s,\ 2d=9j+12z+2$，故
$$
                         T=(8s-1)(j+4z-2).
$$

每个有限像点 $y$ 上记不同参数数为 $r_y$。由 [G5020](../ramification-traces-20261230/integralroots80.md)，因每个轴点的局部次数为 $m_u+1$，必有 $M_y+r_y\le d$。两分支的 $T$ 都为正，但 $\binom{M_y}2$ 也可能来自单个高重参数。
