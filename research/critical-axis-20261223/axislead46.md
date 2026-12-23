# 首项、余数及其位置

## G1797a　法向一次项的确切次数

对于 $U(x,R)-U(x,1/R)$，在 $x^{N-a-2}$ 以前的高次项都已抵消，见 G1400b 及 G1401b。该幂的系数是反演下变号的偶 Laurent 多项式，极阶至多二。由 (1796) 的最高项得到
$$
      [x^{N-a-2}](U(x,R)-U(x,1/R))=\gamma(R^2-R^{-2}).
$$
以 $s=W=R-R^{-1}$ 作 $R=1$ 处参数，$R^2-R^{-2}=sZ$，且 $Z(0)=2$。故
$$
     H(x)=U_s(x,0)\sim\gamma x^{N-a-2}.
                                                               \tag{1797}
$$
同理由 G1406 及两目标各自的 G1401b，$V_s(x,0)\sim (p/q)\gamma x^{N'-a-2}$。这里两式的系数并无额外的二倍，因为比较的是反演差。

## G1797b　终点伸缩的余数

写 $i=2\tau+v,\ n=ci+j_0,\ 0\le j_0<c$。置 $g=nd-\tau b$。用 $d=2\tau-r_0,\ \tau=1+cr_0$ 代入得到
$$
 \begin{gathered}
   0\le g=v-j_0r_0\le v<\tau/2,\\
         b=ki+2j_0+2>ki,\qquad b\ge Bd .
 \end{gathered}                                                 \tag{1797a}
$$
最后一条来自 $n\ge B\tau$。因此终点的初差余数不能遍历 $0,\ldots,\tau-1$。另有 $r_0$ 必偶。事实上 $p$ 与 $2d$ 互素，而 $p=(c-3)d-\tau\equiv r_0+1\pmod2$。特别 $r_0\ge2$，$d$ 偶、$\tau$ 奇。
