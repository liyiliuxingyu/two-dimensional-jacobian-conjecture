# 在四维代数内实际计算行列式

## G5060a　不选择任何代数根

在 $\mathbb C(w)[t]/(ct^4-t^2+w)$ 中，令 $D=2w(1-4cw)$。从 $dt/dw$ 得
$$
             D\,\frac{dt}{dw}=t(1-ct^2-2cw).
$$
用 $1,t,t^2,t^3$ 为基，把 $D^a d^a f/dw^a$ 的四个系数作第 $a$ 行，$a=1,\ldots,4$，得矩阵 $M$。各行代入四根等于右乘 Vandermonde 矩阵。因 $ct^4-t^2+w$ 的判别式是 $16cw(1-4cw)^2$，故 $\Omega$ 与下式只差非零常数，
$$
                   \frac{\det M}{D^{10}}\sqrt w(1-4cw).
$$
这给出用有理函数复算 G5053 至 G5055 的方法。

## G5060b　检验范围

[wronskian80.py](wronskian80.py) 只构造用于首坐标的多项式。在六组数据上，清去基本有限阶后的多项式次数均为 $4q+1-p_0$，并记录两个有限分歧点的额外零阶。另对 $1\le m_1,m_2\le44$ 枚举全部导数分配。见[输出](wronskian.log)。样本不能构成标量方程的解。

[Coincidence.lean](Coincidence.lean) 对导子、切线结果式、行列式和 G5057 的有限求和以及 G5058 的配方作局部验证，见[公理输出](coincidencelean.log)。未形式化曲线的共轭展开、局部交长与整条行列式非零证明。
