# 一段可以保证可逆的范围

## G4271a　最高权的所有方向都在单位圆内

写 $n=2M+\epsilon,\ C_*=\epsilon+1/2$，置 $x=1-1/(4b)$。由 [G4121](../punctured-chart-20261230/finitehyper68.md)，当 $\lambda$ 不是整数时，
$$
      [t^n]F^\lambda=0\quad\Longleftrightarrow\quad
           H_M(M+\epsilon-\lambda,C_*;x-1)=0 .
$$
取 $\lambda=\alpha$ 得 $2(M+\epsilon-\alpha)-C_*=\tfrac12+h/q>0$。由 G4240，若 $x\notin\mathbb R_{\ge0}$，则 $|x|<1$。若 $x\ge1$ 为实数，$H_M$ 的各项非负且常数项为一，也不可能。所以所有最高权允许方向均满足 $|x|<1$，即 $\operatorname{Re} b>1/8$。

## G4271b　另一组方向的模

对 G4270 的非整数 $\lambda=\theta+1$，置 $A'=M+\epsilon-\lambda$，有
$$
        A'>0,\qquad 2A'-C_*=\tfrac12+(h+2i-2q)/q .
$$
若 $2(h+2i)<3q$，则 $0<A'<C_*/2$。按 G4256 交换参数，所有第二组根满足 $|x|>1$，不能和第一组重合。因此在此范围后半段的两列也独立。奇数 $q$ 不会有边界等号。其余范围仍待研究。

[shifted70.py](shifted70.py) 符号计算两种初始行列式，并按普通二项求和抽查 $424$ 组系数，见[记录](shifted.log)。上述推导只给必要条件，未证明一般奇数次数无解。
