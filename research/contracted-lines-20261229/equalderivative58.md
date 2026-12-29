# 同次两个目标的外积约束

## G3233a　导数中恰有一个最高幂消去

沿用 G3232 的 $k=n$。写参数为 $t=U/V$，仍取互素代表。设 $e$ 为 $G$ 中小于 $n$ 的最大幂次，则 $1\le e<n$，因为三式独立。由 (3231) 知 $\deg t>0$。置
$$
       d=\deg U,\quad h=\deg V,\quad \tau=d-h>0,\quad
       J=n X t^{n-1}+Y G'(t)=S V^{2-n}/M_2,\quad K=-\deg J .
$$
同时有
$$
                 n+tJ=Y(tG'-nG),\qquad
                 \deg(n+tJ)=e\tau-x .
$$
若 $K>\tau$，左边次数必为零，于是 $x=e\tau$。

## G3233b　间隔必须足够大

对 $1+X t^n+Y G(t)=0$ 取两次外微分，如 G3208 得
$$
                  J[J,t]=-t^{n-1}(nG-tG')[X,Y].
$$
右边非零。由 $\deg [X,Y]=-2x-p-q$，总次数给出
$$
              p+q\ge 2K+(n+e-2)\tau-2x+2 .                 \tag{3233}
$$
若 $K\ge p+q$ 且 $K>\tau$，代入 $x=e\tau$，右边至少为 $2K-\tau+2>K$，矛盾。若 $K\ge p+q$ 且 $K\le\tau$，则在 $2x\le nK$ 的附加条件下，右边至少为 $eK+2>K$，仍矛盾。
