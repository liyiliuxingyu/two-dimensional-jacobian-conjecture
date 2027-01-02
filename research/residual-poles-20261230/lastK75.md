# 极阶为一时先把常数平移掉

## G4672a　恢复两个平面坐标

续 G4669，单支撑、一个匹配根、负方向、$q\ge2$。现在
$$
                       K=1,\quad M=e+2,\quad k=R .
$$
由 G4665，$r=0,s=1$，而 $w=b^M(x-P(b))$ 为平面多项式，因为 $P$ 最低幂至少 $-M$。由于 $w$ 在 $b=0$ 是常数，且该直线保持，减去此常数后仍用 $w$ 记新函数，调整 $A$ 的自变量。于是
$$
      w=b^M x+g(b),\qquad g(0)=0,\quad\deg g=M+R,\qquad
                       f=1+b A(w),\quad \deg A=q .
$$
$g$ 的次数来自 G4663，$w$ 和 $b$ 只在 $b\ne0$ 图中直接作为坐标。

## G4672b　两个乘子

写
$$
       b'=\epsilon b/f,\qquad w'=\chi w,\qquad
       \epsilon^2=\chi^2=1,\qquad \epsilon A(\chi w)=-A(w).
$$
最后一式来自 $f'=1/f$。用 $db\wedge dx=b^{-M}db\wedge dw$ 得到
$$
                  \mathcal J=\chi\epsilon^{1-M} f^{M-2}.
$$
直线 $\mathcal L=\{b=0\}$ 上的切向乘子为 $\chi\epsilon^{-M}$，因为法向乘子为 $\epsilon$。当切向乘子为一时，仿射直线上的对合必为恒等。反号时恰有一个固定点。
