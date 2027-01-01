# 最高纵次何时由局部数据决定

## G7192a　真低次映射的像

令 $\eta_k=\dim\mathcal W_k-\dim\mathcal W_k^-\in\{0,1\}$。由 G7188，$\eta_k\ge\mu$。比较 G7191 两行，或在两张映射中扣掉核，可得
$$
           \beta_k^--\beta_k=1-\eta_k,\qquad
           \tau_k^--\tau_k=\eta_k-\mu .
$$
若 $\mu=1$，任何已实现数据都可在任意给定的纵首系数下实现，因为可加 $P^k$。若 $\mu=0$，同一组已实现数据只差常数，所以纵首系数唯一，作为数据的线性函数。

## G7192b　只差一个线性条件的情形

若 $\delta=1$ 且 $\mu=0$，加宽映射满，于是可定义
$$
         \lambda_k:J_k\longrightarrow\mathbb C,\qquad
                  \lambda_k(\Phi_k T)=[y^{kB_0}]T/a_0^k .
$$
取任意 $T$ 提升便可。该式是常数，由 G7188 与 [G7034](../paired-branches-20270101/localnecessity105.md)。$\lambda_k$ 非零恰当 $\eta_k=1$，且 $\operatorname{im}\Phi_k^-=\ker\lambda_k$。对 $F,G$ 对应的 $k=ug_0,vg_0$，$\eta_k=1$，所以这些层确实各缺一个条件。

若 $k'>k$，按 G7190 把 $J_k$ 视为 $J_{k'}$ 的坐标子空间。任意低层提升作为高层元素仍只有原系数，且高层纵首项为零。故 $\lambda_{k'}$ 在 $J_k$ 上恒为零。
