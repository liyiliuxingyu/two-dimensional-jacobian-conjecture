# 两组符号与二次系数消元

## G4686a　归一化不丢失非零系数

在 G4685 中置 $R_0=F_0'$，以 $w=\alpha z$ 换元。取 $\alpha^{2q+1}=\kappa/([w^q]B)^2$，$\beta=1/(\alpha^q[w^q]B)$，则 $\beta^2=\alpha/\kappa$。新未知量按以下方式取值
$$
       \widetilde B=\beta B(\alpha z),\quad
       \widetilde p=p(\alpha z)/\kappa,\quad
       \widetilde R_0=\alpha R_0(\alpha z)/\kappa .
$$
两个方程不变形，$\kappa$ 变为一，$c$ 变为 $\alpha c/\kappa^2$，$\widetilde B$ 首一且常数项为零。第一式在每个次数 $i$ 的乘子 $1-2i$ 非零，因此可以直接消去 $p$。

## G4686b　实算范围

[oddequations75.py](oddequations75.py) 检查三组固定指标、四次式单根、反号指数及 G4685 的两条行列式。然后对 $q=1,2$ 保留全部未知系数，对第二式各系数生成的理想在有理数域求 Gröbner 基，均得到 $[1]$。见[记录](oddequations.log)。特别是 $q=2$ 的十式七元系统即使允许 $c=0$ 也不相容。$q=1$ 仅为方程的交叉检查。

[LastSign.lean](LastSign.lean) 验证十一条局部命题，包括两种行列式的展开及次数界，见[公理报告](lastsignlean.log)。没有形式化完备化、商面归约或 Gröbner 基的计算过程。
