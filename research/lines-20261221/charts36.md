# 剩下两型用同一张图

## G960a　两个尺度合并

现在取 (892a) 第二行，
$$
        u=3,\quad q=2,\quad n=c-2\ge1\text{ 为奇数},\quad
                                  p=3n,\quad d=n+1 .
$$
仍在 G899 的单底值两根情形。共同截断已由 G898 排除。由 G954、G959，只余下列两型。取 $X=Z-\Theta(t)-\beta$，其中 $\Theta$ 为适当整幂多项式，无常数项。
$$
 \begin{array}{c|c|c}
        &\text{次数零的图}&\text{其余图}\\\hline
   \mathrm{I}& X=O(1)\ (l=1)& X=\pm\sqrt{x t}+O(1),\quad x\ne0\\
   \mathrm{II}& X=O(1)\ (l=2)& X=a t+x/a+O(1/t),\quad a\ne0
 \end{array}                                                   \tag{960}
$$
第一行取固定截断的正次部分，另两张图旋转，首项相反且中间没有别的正指数。第二行取两份合成截断的正次部分，另一张图的常数项记成 $x/a$。第一行令 $a=0$，第二行允许 $x=0$。

## G960b　双有理换元

置
$$
      W=X^3/t-aX^2-xX,\qquad w=W/X,\qquad
      X=W/w,\qquad t=\frac{W^2}{w(w^2+xw+aW)} .              \tag{960a}
$$
由 $dW\wedge dw=(WX/t^2)\,dt\wedge dX$，两目标满足
$$
   J_{W,w}(U,V)=\kappa W^{-2d} w^{n+1}(w^2+xw+aW)^n .          \tag{960b}
$$
此处及下文的 $\kappa$ 可吸收坐标及目标常数倍。
