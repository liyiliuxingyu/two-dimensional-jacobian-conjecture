# 在两个重根终点同时伸缩

## G1798a　支集的整数格

用 $s=R,1/R$ 分别表示两端的极点参数，令 $u=r^{-1}$，并令
$$
     w=1/s=u^{d/2},\qquad X=u^\tau Y,\qquad x=u^{r_0/2}Y .
$$
在正负端写
$$
      A_\pm(Y,u)=u^{-kq\tau}\mathcal P_\pm(u^\tau Y,w)
                  =u^q U(x,R),
      \qquad C_\pm(Y,u)=u^p V(x,R).
$$
最后的换算由 $Bd/2-k\tau=1$ 得到。本章用 $C_\pm$ 表示第二目标的伸缩式，参数 $C$ 仍为二。

$A_\pm$ 是多项式。事实上 G1400a 的 $kq$ 个重根均在 $X$ 中有阶至少 $2\tau/d$，伸缩后各自贡献 $u^\tau$，余下的根有界。另由 G1400a 的偶性，$u^hY^I$ 来自唯一可能的 $w^{2m}X^I$，满足
$$
        h=dm+\tau(I-kq),\qquad m\ge0 .
$$
故 $A_{\pm,h}=[u^h]A_\pm$ 满足
$$
     \deg A_{\pm,h}\le kq+\lfloor h/\tau\rfloor,\qquad
          \tau(I-kq)\equiv h\pmod d .
                                                               \tag{1798}
$$
第二目标将 $q$ 换成 $p$ 即可。

## G1798b　不同项的更强界

记 $\Delta A_h=A_{+,h}-A_{-,h}$。差式中 $m\ge n$，所以
$$
        \deg\Delta A_h\le kq-b+\lfloor(h-g)/\tau\rfloor .
$$
由 (1796) 的最低两次，必有
$$
      \Delta A_g\sim\gamma Y^{kq-b},\qquad
      \Delta A_{g+\tau}\sim(q-i)\gamma Y^{kq-b+1}.              \tag{1798a}
$$
对 $\Delta C_h$ 同有次数界，只须换成 $kp$。这里需要用到 G1406。
