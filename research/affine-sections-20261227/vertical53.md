# 第一图的两次消元

## G2474a　把竖线的像写成三次曲线

继续使用 G2470 的未伸缩短式，特别 $C'(0)=E'(0)=0$。置
$$
       S=(C-E)/w,\qquad h=B-ES,\qquad \lambda=wL .
$$
则 $S(0)=0,\ h(0)=\delta\ne0,\ \deg S\le r,\ \deg h\le q$。用 $x,y$ 作两个独立目标坐标，令
$$
        d_y=y-Q(w),\quad U=x-P(w)-S d_y,\quad V=d_y+h .
$$
关于 $x,y$ 的这次坐标变换在 $\mathbb C[w]$ 上可逆。代入 $x=X,y=Y$，就有
$$
             d_y=wL^2+EL,\qquad U=LV .
$$
消去 $L$ 得到一个多项式
$$
            D=wU^2+EUV-d_y V^2 .                              \tag{2474}
$$
以下字母 $D$ 专指三变量方程，与旧卷的配方多项式不同。

## G2474b　不能任意除以 w 或 V

$D$ 确为整张像的约化方程。在 $V\ne0$ 上以 $L=U/V$ 恢复第一图，而 $V$ 不整除 $D$，因模 $V$ 得 $wU^2$。具体地，局部化所得的环就是 $\mathbb C[L,w,1/V]$，故 $D$ 不可约，且无重因子。另有三条恒等式
$$
 \lambda^2+E\lambda=w d_y,\qquad
      \lambda V=w U,\qquad (\lambda+E)U=d_y V .              \tag{2474a}
$$
它们使在 $V=0$ 附近仍可用一个整元恢复曲面。这一点将用于计算投影损失的信息。
