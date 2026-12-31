# 平移方程在一般次数的截断

## G5221a　使用已知次数限制

下面取 [G4956](../shift-relations-20261230/quadraticagain79.md)、[G4958](../shift-relations-20261230/centernormal79.md)、[G4966](../shift-relations-20261230/thirddivdiff79.md) 的保留情形。于是 $j\ge2$ 为偶数，
$$
 \begin{gathered}
 a=2j-1,\quad z=\deg R\ge1,\quad z\ne2a,\qquad
 t=2z+1-j/2\ge1,\\
 B=D/A,\quad F=G-D^2/A,\quad p=k+2rB+3hB^2,\\
 \deg_\infty F'=t-1,\qquad \deg_\infty p=t+j .
 \end{gathered}
$$
如 G5169，允许尺度 $L$，行列式右边为 $wX^4-4LX^2+16cL^2$。原输入一定可取 $L=1$。这里 $R$ 恢复为 $2P$，$P$ 指 G5205 中的参数。

## G5221b　固定中心后的线性问题

令 $g$ 为 $F'$ 在无穷的多项式部分，$H_D=(\operatorname{quo}(D^2,A))'$，则 $G'=H_D+g,\ \deg g=t-1$。由 $r=(w^2R-3hD)/A$，有 $\deg r\le3j+z$。$p$ 的次数还给 $\deg k\le m_0=3j+2z$。故原二次项等式为
$$
             \mathcal L(k)+3hg=4D'r-2Dr'-4L-3hH_D .
$$
右端次数至多 $m_0+2j-1$，且 $m_0\ge j+t$，可直接用 G5218。$R$ 给定时，这是一个具有固定像空间的仿射求解问题。
