# 平面上切线族的有理提升问题

## G3114a　不预设曲线的另一条路线

从这里暂时离开公共分母和矩形参数。取任意平面多项式 Keller 对 $(P,Q)$，即 $[P,Q]\in\mathbb C^*$。下文的 $P,Q$ 指整个目标。取 $f,g\in\mathbb C[w]$ 满足
$$
                n=\deg f\ge1,\qquad g'=w f' .
$$
所考察的切线族来自 [Gao，第 3.1–3.2 节](https://arxiv.org/pdf/2608.00222#page=6)。将原文参数换成斜率、沿线位移换成第一坐标的增量，得
$$
       X=f(w)+\gamma,\qquad Y=g(w)+w\gamma .                \tag{3114}
$$
允许 $g$ 有任意积分常数。只取上述二维代数模型作为问题来源。以下平面论证不以任何高维结论为前提。

**问题。** 能否在 $\mathbb C(x,y)$ 中找到 $w,\gamma$ 使 (3114) 成立，且
$$
   X=P^a Q^b,\qquad Y=P^c Q^d,\qquad
   a,b,c,d\in\mathbb Z,\qquad |ad-bc|=1 ?
$$
允许负指数、任意源有理函数及可约的坐标纤维。给 $X,Y$ 另乘非零常数可吸收到 $P,Q$。后文将给出否定答案。不假定一般 Keller 对有这种表示。

## G3114b　次数和行列式

令 $h=g-wf$，则 $h'=-f$，若 $f$ 的首系数为 $l$，则 $h$ 的首项为 $-l w^{n+1}/(n+1)$。消去位移得
$$
 h(w)+Xw=Y,\quad h'(w)+X=\gamma,\quad
               dX\wedge dY=\gamma\,dX\wedge dw .            \tag{3114a}
$$
$X,w$ 代数无关，否则 $X,Y$ 也相关。在 $\mathbb C(X)$ 上，$w\mapsto Y$ 的次数恰为 $n+1$，$w\mapsto f(w)$ 的次数恰为 $n$。这可直接以无穷处唯一极点的阶数和多项式方程的次数上下夹住。由塔式，
$$
                        \gamma\notin\mathbb C(X,Y)
                                   =\mathbb C(P,Q) .          \tag{3114b}
$$
否则 $f(w)=X-\gamma$ 也在该子域，导致 $n+1\mid n$。
