# 整除判据的双向形式验证

## G6627a　在多项式环上再取多项式环

[VerticalCenter.lean](VerticalCenter.lean) 在任意域 $k$ 上令 $F\in k[X]$ 在域中每个根处导数非零。对多项式 $b(X)$ 和 $m\ge2,\ a\ge1$ 证明在 $k[X][Y]$ 内
$$
 \begin{aligned}
      X^{ma}\mid F(b+X^{(m-1)a+1}Y)
      \quad\Longleftrightarrow\quad&
      a=1,\quad F(b(0))=0,\\[-2pt]
       &X^m\mid b-b(0).
 \end{aligned}
$$
证明从二元整除式抽出 $Y$ 的零次和一次系数，对 $F$ 在 $b(0)$ 处分解并用 $X$ 的素性。反向直接利用同一分解。取 $F=C_m(1-X^2)$ 和 $Y=Cy$ 恰覆盖 G6609 的整除部分。根的单性由 [G6580](../double-origin-20261231/normpoly99.md) 手证。九条定理的依赖见[记录](verticalcenterlean.log)。

## G6627b　额外精确样本

[centers100.py](centers100.py) 按两个符号核对 30 个多项式的普通根，另算 32 组留数与面积、7140 组普通或带符号的旋转支集。对
$$
                      L=z^9(z-1)^3,\quad R=2z(z-1),\quad n=6
$$
重算 16 组开根前后的辅助方程和六次比值。见[日志](centers.log)。这组测试数据只解辅助方程，没有提供两张平面上的 Keller 反例。
