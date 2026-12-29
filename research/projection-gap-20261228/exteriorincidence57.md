# 外微分把两个雅可比精确联系起来

## G3174a　第二次微分

沿用 G3173，先假定 $B,C$ 线性无关。记 $b(w)=B(w,1),\ c(w)=C(w,1)$，并置
$$
       J=S V^{2-n},\qquad W=B_\xi C_\eta-B_\eta C_\xi .
$$
由 (3173a) 除以 $V^n$，
$$
                J\,dw+b\,dP+c\,dQ=0 .
$$
作外微分得
$$
       dJ\wedge dw + (b'c-bc')\,dP\wedge dQ/J=0 .
$$
其中 $dw\wedge dP=c\,dP\wedge dQ/J$，$dw\wedge dQ=-b\,dP\wedge dQ/J$。$S$ 为常数，所以
$$
     dJ\wedge dw=(n-2)S V^{-n}dU\wedge dV,\qquad
            W(U,V)=n V^{2n-2}(b'c-bc') .
$$
第二式由 $B,C$ 的齐次 Euler 公式给出。因此有多项式恒等式
$$
       n(n-2) S^2[U,V]+W(U,V)[P,Q]=0 .                      \tag{3174}
$$

## G3174b　非零性和共同因子

$B,C$ 线性无关，故有理函数 $b/c$ 的导数不恒为零。$w$ 非常值，故 $W(U,V)\ne0$。若 $n=2$，(3174) 立即矛盾。若 $n>2$，则 $[U,V]\ne0$，所以 $U,V$ 代数无关。

若 $B,C$ 有共同一次因子 $L$，则 $L(U,V)$ 非常值。取它的任一素因子，在该因子上 $B,C$ 和 $A$ 同时消失，和 G3173b 一样矛盾。故 $B,C$ 没有共同射影零点。这个结论只在得到 $[U,V]\ne0$ 后使用，以免某个一次式代入后成为非零常数。
