# 把二进比较扩展到任意半径

## G765a　重新配方

本章起独立研究 (762)、(762a)。保留 $c=B(0)=-b/2$，置 $\delta=B^2-D$。将式子中的 $D^2$、$B^2D$ 和 $B^4$ 配方，得等价式
$$
     3\big(\delta^2-w\delta-w^3-2cB(\delta-w^2)\big)
                             =2 w D(D'+1).                   \tag{765}
$$
如 G581a，对每个指定次数、指定是否 $c=0$ 的复解问题，先取同条件的代数解，再任取绝对值 $|2|=1/2$ 的延拓。以下取 $R\in 2^{\mathbb Q}$，有足够多的这类半径以包含全部下述折点。用 $\|\cdot\|$ 表示系数绝对值的最大值，取 $|\tau|=R$，并取 $|\rho|=H$，其中
$$
  H=\max\left\{\|B(\tau z)\|,\sqrt{2R},\
                  \sqrt2\,R^{3/4},\ (2|c|R^2)^{1/3}\right\}.
$$
定义
$$
  A=B(\tau z)/\rho,\quad C=c/\rho,\quad
  Z=\delta(\tau z)/(2\rho^2),\quad
  \alpha=\tau/(2\rho^2),\quad
  \lambda=C\alpha\tau,\quad \mu=\alpha^2\tau.
$$
除 $Z$ 待证外，这些量均整，即绝对值或系数范数至多一。在此处 $\rho$ 为缩放常数，与分离树的极阶无关。

## G765b　保留三个较低项

用 $\theta=z\,d/dz$，将 (765) 除以 $4\rho^4$ 后恰有
$$
 \begin{aligned}
     3\big(Z^2-\alpha z Z-CA Z+\lambda z^2 A-\mu z^3\big)
        =(A^2-2Z)(A\theta A-\theta Z+\alpha z).
 \end{aligned}                                                  \tag{765a}
$$
若 $Z$ 不整，除以其绝对值最大的系数的平方再约化，只有左边平方项留下，矛盾。因此 $Z$ 整。并且
$$
       Z(0)=C^2,\quad [z]Z=\alpha,\quad A(0)=C,\quad [z]A=0 .
$$
(765a) 在 $|\alpha|<1$ 也保留了 $Z$ 的尺度。这是继续越过 G583 的起点。
