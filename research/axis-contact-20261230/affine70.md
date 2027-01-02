# 用仿射向量场移动二次式

## G4212a　系数与次数无关的恒等式

令 $A,B$ 为任意形式级数，$b\ne0$ 为常数。记
$$
 \begin{aligned}
  D&=A(z)+B(z)t+bt^2,\qquad H(z)=B^2-4bA,\\
  M&=2b A'-BB',\qquad L=(H(z)B'+MB)/(2b).
 \end{aligned}
$$
右边的导数均关于 $z$。则
$$
                 H(z)D_z=M(tD_t-2D)+LD_t .
$$
线性项由 $-MB+2bL=H(z)B'$ 得到，常数项由 $-2MA+LB=H(z)A'$ 得到。双方都没有 $t^2$ 项。

## G4212b　固定个数的系数

设 $A(0)=1,\ H(0)\ne0$，取 $R$ 为 $D^\theta$ 的常数倍，$R_r=[t^r]R$。链式法则给
$$
  H(z)R_r'=M(r-2\theta)R_r+L(r+1)R_{r+1}.
$$
若所需的最高下标为 $n$，再由 $D R_t=\theta D_tR$ 得
$$
   A(n+1)R_{n+1}=(\theta-n)B R_n+b(2\theta-n+1)R_{n-1}.
$$
给定 $R_{n-4}(0),\ldots,R_n(0)$，两式决定这五个级数的全部系数。每次先由第二式求当前的 $R_{n+1}$ 系数，再用第一式上升一个 $z$ 次数。除数为 $n+1$、$H(0)$ 与正整数的乘积。
