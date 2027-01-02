# 恢复余二类的线性部分

## G4159a　只固定最高三次式

回到 G4134，以下 $h\equiv2\bmod3$，保留 $\gamma\ne0$。记
$$
  H=1-4b,\qquad \alpha=p/3,\qquad
  T=\frac H{2\alpha-n+1},\qquad \Lambda=-3bH=bhT .
$$
有 $p=3w+h,\ n=2w+h+1,\ w=ah$。此处 $H$ 与微分算子 $H_j$ 分开。按 G4135 展开 $V,U$，记 $C=c+\gamma t$，则
$$
 \begin{aligned}
 V&=Y^3 F+Y^2G+YC,\qquad G=d+et,\\
 H_j y&=3F y'-jF'y,\quad K_j y=2G y'-je y,\\
 L_j y&=C y'-j\gamma y .
 \end{aligned}
$$
把 $U$ 减去若干 $V$ 的整数次幂倍数，保持总次数 $p$。以下不令 $\gamma=1$，因为同时缩放 $X,Y$ 的自由度还会作用于 $d,e$。

## G4159b　归一化

沿用 [G4084](../punctured-chart-20261230/neighbors68.md) 和 [G4112](../punctured-chart-20261230/mixedtail68.md) 的结论。记 $l=[t^{n-2}]F^{\alpha-1}\ne0$，$c_0=Y_0(0)\ne0$，将 $Y_i$ 与 $R_i$ 都除以 $c_0\alpha l$，分别记作 $P_i$ 与 $\widehat R_i$。则
$$
  [t^{n-1}]P_0=T,\qquad
  \widehat R_0=\Lambda t^n,\qquad
  \widehat R_2=\Lambda w(\gamma/b)t^{n-1}.
$$
负下标为零，仍有
$$
 H_{p-i}P_i+K_{p-i+1}P_{i-1}+L_{p-i+2}P_{i-2}=\widehat R_i.
$$
