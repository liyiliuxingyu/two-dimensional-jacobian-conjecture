# 每个正首项都比原线重

## G7229a　半数等号也不允许

若 $M\le b$，则 G7228 右侧至少为 $b\rho_i$。但由 [G6919](../simple-directions-20270101/verticalends103.md)，
$$
          \rho_i=1+S E_i>E_i/g_0,\qquad b\ge1 ,
$$
矛盾。因此
$$
               M>b,\qquad B_c<B/2,\qquad
                      m_0\ge 2b+1\ge3 .
$$
最后两个推论来自 $M+b\le m_0$。由于普通矩形存在高重根，$B/g_0\ge3$ 无须另加假设。因而 G7224 所留四根且 $\delta=1$ 的 $m_0=2$ 边界已经排除。

## G7229b　首幂分母与距离下界

若 $d$ 既约分母为 $q$，这一非零首项在共轭下出现 $q$ 个系数，给出互不相交的 $q$ 个同质量组。由此
$$
        qM+b\le m_0,\qquad
        q\le\left\lfloor\frac{m_0-b}{b+1}\right\rfloor .
$$
同时 G7228 重排给
$$
     (M-b)d\ge M\rho_i-E_i/g_0
                    =M+(SM-1/g_0)E_i>M .
$$
所以每个含正末组的首项都满足 $d>M/(M-b)$。这条距离界还保留了原线质量，既不假定末组本身只有一个，也不要求正组达到同一尺度。
