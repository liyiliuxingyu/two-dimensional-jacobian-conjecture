# 从任意形式延拓到判别终止

## G7808a　所研究的系数环

接 [G7807](../resonance-20270102/continued114.md)，全卷在特征零上，涉及开根或零点时取复数。固定
$$
 \begin{gathered}
 k\ge3,\quad a\ge1,\quad m=3k-1,\quad b=m-3,\quad N=m+b,\\
 u=k+am,\quad v=k-1+ab,\quad n=u-v=3a+1,\quad S=u+v .
 \end{gathered}
$$
这里 $a$ 即前卷的 $a_0$。有 $3u=1+nm,\ 3v=1+nb,\ 3S=2+nN$。取 [G7797](../resonance-20270102/lowerhigher114.md) 的 $F,G\in\mathbb C[[s]][X]$，横次至多 $3u,3v$。$X^h s^j$ 只在 $uh-nj\le K$ 出现，按目标取 $K=u,v$。

## G7808b　首式和几何最高列

在 $X=w^up,\ s=w^{-n}$ 下首式分别为 $w^u A(p),w^v D(p)$。记
$$
  A=p\phi(p^n),\qquad D=p\psi(p^n),\qquad
  uAD'-vA'D=n\lambda p ,
$$
$\phi,\psi$ 首一，次数 $m,b$，$\lambda\ne0$。要求 $F_XG_s-F_sG_X=\lambda X$。几何最高列另指
$$
        [X^{3u}]F=R^u,\quad [X^{3v}]G=R^v,\quad R=s^m(1-s).
$$
这是 [G7450](../mixed-primitives-20270102/xdegrees110.md) 在平移常数为一、按首式缩放后的输入。以下先检查形式递推，再问添加这两列是否足以强迫终止。
