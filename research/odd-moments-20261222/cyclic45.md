# 中心不换根时的同余

## G1735a　一次消去保持旋转

在 G1734 中设平移 $\psi(s)$ 只含整数幂，$\sigma=p/q$ 为既约分数。此处 $p,q$ 只在本节表示斜率的分子、分母。取 $s=t^q$，则
$$
                (t,X)\longmapsto(\zeta t,\zeta^{-p}X),
                                 \qquad \zeta^q=1
$$
保持 $s,y$ 不变。因此 $A,B$ 各自不变，$t^M\Phi$ 也不变。若当前余项不变，提取任意一层 $t^jQ_j$ 仍不变，于是 G1734a 所减完整函数也不变。归纳至 $D$ 层，$t^D T(X)$ 不变。

## G1735b　同时看两个最高项

先看 $t^M\Phi$，再看 $t^D T$ 的无穷处最高幂，得
$$
             M\equiv pN_0,\qquad D\equiv p(E_0-N_0)\pmod q .
$$
因 $M+D=qe+p$ 且 $\gcd(p,q)=1$，有
$$
                  \boxed{\quad E_0\equiv1\pmod q .\quad}        \tag{1735}
$$
不能无条件在每个子层使用 (1735)。若 $\psi$ 包含分数幂，整个换根群可能把该中心送到另外一个中心。(1734) 本身不需要这一附加条件。
