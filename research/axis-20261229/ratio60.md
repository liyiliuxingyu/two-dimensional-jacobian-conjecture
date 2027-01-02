# 在一个参数的零点估计另一个参数的比

## G3401a　两个相邻下标夹住所需频率

令 $\alpha=1/3,\ \beta=2/3$。在 $P_l^\alpha(\sin\phi)=0$ 处，由 $l$ 偶及 (3399)，
$$
        (l+\alpha)\phi+\epsilon_\alpha(l+\alpha)
                           \equiv\pi/2\pmod\pi .
$$
置 $\epsilon_0=\epsilon_\alpha(l+\alpha)$，$\epsilon_+=\epsilon_\beta(l+\beta)$ 和 $\epsilon_-=\epsilon_\beta(l-1+\beta)$。按 G3400，
$$
    0<\epsilon_+<\epsilon_0<\epsilon_-<2\phi/3,\qquad
                       \epsilon_0<\phi/3 .
$$
因此 $P_{l-1}^\beta\ne0$，按 (3399) 取比，得
$$
 \frac{P_l^\beta}{P_{l-1}^\beta}
 =\frac{|I_\beta(l+\beta)|}{|I_\beta(l-1+\beta)|}
     \frac{\sin(\phi/3+\epsilon_+-\epsilon_0)}
          {\cos(2\phi/3-\epsilon_-+\epsilon_0)} .
$$
两个角分别在 $(0,\phi/3)$ 和 $(0,2\phi/3)$ 内，模长比小于一。故记此比为 $z$ 时，
$$
            0<z<\frac{\sin(\phi/3)}{\cos(2\phi/3)}
                         =t-\cos\phi\,\tan(2\phi/3)<t .     \tag{3401}
$$

## G3401b　回到一次位移

对 $N^{1/3}$ 求导或用 [G3154](../projection-gap-20261228/realzeros57.md)，有
$$
      b=-\tfrac23(P_l^\beta-tP_{l-1}^\beta),\qquad
      a=-\tfrac23(tP_l^\beta-P_{l-1}^\beta).
$$
第一式由 $(u\partial_u-2/3)N^{1/3}$ 读出，第二式由 $\partial_u N^{1/3}$ 读出。这就独立证明了 $b\ne0$，且
$$
      h=\frac{1-tz}{t-z}=t+\frac{1-t^2}{t-z}.
$$
它随 $z$ 递增。把 (3401) 的两个端点代入，下端为 $1/t$，上端为 $t+\cos\phi\cot(2\phi/3)=1/(2\sin(\phi/3))$。这给出 (3398a)。整个推导未用旧的微分方程相位误差估计。
