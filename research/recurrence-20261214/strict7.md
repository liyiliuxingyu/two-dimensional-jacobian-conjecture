# 两个次数等号的排除

沿用 [A58、A59](gap7.md) 的约化系统，所有系数均在特征 $p=4l-3$ 的代数闭域中，$l\ge3$，$p$ 为素数。记 $N=2l$，这里 $N$ 只记首一多项式 $D$ 的次数。取 $s=\deg b,\ a=\deg A=4s-N$，已知 $2\le s<l,\ a\ge2$。仍用
$$
 C=b+h/2,\qquad W=4xAC'-(NA+xA')C .
$$
本章用到 $A_0=h^2,\ A_1=b_1=0,\ b_0=-h,\ D_1=-4e$、(51)、(52) 及
$$
       \deg W=7s-4l .
$$
最后的等式在 $h=0$ 时也成立，因为 A59 中最高项的计算仅用了 $a\ge2$ 和 $2(s-l)\ne0$。

## A60　两个常数消失时的严格界

**结论。** 若 $h=\lambda=0$，记 $t=\operatorname{ord}_0 b$，则
$$
                   7s>4l+3t,\qquad t\ge2 . \tag{60}
$$
由 A55 和 (52)，$e\ne0,\ c=0$。写 $b=x^tf,\ A=x^{2t}g$。这两个多项式 $f,g$ 的常数项均非零，因为 $D$ 在原点为单零，而 $AD=b^2(b^2-4ex)$ 在原点的阶为 $2t+1$。于是
$$
 W=x^{3t}\bigl((2t-N)gf+4xgf'-xg'f\bigr).
$$
括号的常数项非零，因 $t\le s<l$ 且 $0<2(l-t)<p$。所以只需排除 $W=\gamma x^{3t}$、$\gamma\ne0$。

假设发生等号。置 $r=\deg f=s-t$。由 $7s-4l=3t$ 得 $7r=4(l-t)$，所以 $r$ 为正且是四的倍数。先在原点应用
$$
                3A=2xD'-3D+6b^2-4ex .
$$
对 $2\le i<2t$，系数 $2i-3$ 非零，故 $D\equiv-4ex\pmod{x^{2t}}$。将乘积式除以 $x^{2t+1}$ 得
$$
      g(D/x)= f^2(x^{2t-1} f^2-4e),
      \qquad g\equiv f^2\pmod{x^{2t-1}}.
$$
算子 $x\,d/dx$ 保持该模数下的同余，故
$$
        \gamma\equiv(2t-N)f^3+2x f^2 f'\pmod{x^{2t-1}} .
$$
若 $r\le2t-2$，取 $f$ 首个非零正次项的下标 $i$。右边 $x^i$ 的系数为 $2(i-3(l-t))f_0^2 f_i$，它非零，因为 $i\le s-t<l-t$ 且 $3(l-t)<p$。这与左侧为常数矛盾。因此 $r\ge2t-1$。

现在对 $f$ 的任一根 $\alpha$ 考察。它非零，故 $W(\alpha)\ne0$，从而 $A(\alpha)f'(\alpha)\ne0$。于是 $b$ 在此为单零，而 $b^2-4ex$ 不为零，由乘积式知 $D$ 在此恰是二重零。再用 (51) 得
$$
           3A(\alpha)=-4e\alpha,\qquad
           16e f'(\alpha)=-3\gamma\alpha^{2t-2}.
$$
第二式由 $W(\alpha)=4\alpha A(\alpha)\alpha^t f'(\alpha)$ 代入得到。因 $f$ 有 $r$ 个单根，且第二式两侧作为 $\alpha$ 的多项式均次数小于 $r$，它必为恒等式。又 $r<p$，故 $r-1=2t-2$，与 $4\mid r$ 矛盾。这证明了 (60)，并没有预先假定 $D$ 的根重数。

## A61　排除常数导数式

**结论。** 在本章全部情形都有
$$
                         7s\ge4l+2 . \tag{61}
$$
A59 已排除 $7s-4l=1$，当 $h=0$ 时 A58 还有更强的界。以下反设 $7s=4l$，故 $h\ne0$、$W=\gamma\ne0$ 为常数。由次数关系
$$
          s=2a,\qquad N=7a,\qquad p=14a-3 .
$$
由于 $N$ 为偶数，$a$ 也是偶数。若 $a=2$ 则 $p=25$，故 $a\ge4$。

**再比较一次高次项。** 写 $U=D-x^N,\ E=C^4-L$。由 $L$ 的公式有 $\deg E\le 2s+1=4a+1$。令 $V=C^4-x^NA=E+AU$，由 A58 知 $\deg V\le 2s+a=5a$。把这个分解代入 A58 的微分式，得
$$
 \gamma C^3=xAE'-(NA+xA')E+A^2(xU'-NU).
$$
因 $2N=3$ 在剩余域成立，(51) 给出
$$
     xU'-NU=3A/2-3B,\qquad
     B=C^2-h^2/4-2ex/3 .
$$
从而 $C^2(\gamma C+3A^2)$ 的次数至多 $5a+1$。除去次数 $4a$ 的 $C^2$，取 $\kappa=-3/\gamma$，知
$$
                   \deg(C-\kappa A^2)\le a+1 .
$$
将四次幂之差分解，用 $\deg C=\deg A^2=2a$ 得 $\deg(C^4-\kappa^4 A^8)\le7a+1$。再减去 $V$ 并除以 $A$，可知
$$
                   \deg(\kappa^4 A^7-x^{7a})\le6a+1 .
$$
若某一差为零，以上次数上界按自动成立理解。

**只剩三个系数。** 比较 $x^{7a-i}$，依次取 $i=1,\ldots,a-2$。每一步 $A_{a-i}$ 的系数为 $7\kappa^4 A_a^6\ne0$，其余项都含已消去的中间系数，故 $A_{a-1},\ldots,A_2$ 全为零。再用 $A_1=0$，有 $A=h^2(1+\eta x^a)$，其中 $\eta\ne0$。

同样从 $C^4=x^{7a}A+V$ 依次比较 $x^{8a-i}$，$1\le i<2a$。当 $a\nmid i$ 时右边该系数为零，左边除 $4C_{2a}^3 C_{2a-i}$ 外，若其余项非零则 $i$ 是此前若干下降下标之和，归纳知这些下标都是 $a$ 的倍数，矛盾。故写 $y=x^a$ 可得
$$
             C=h(-1/2+u y+v y^2),\qquad v\ne0 .
$$
这里 $u,v$ 只是本节两个常数。比较 $y^8,y^7,y^6$，因 $\deg V\le5a$，得到
$$
       h^2 v^4=\eta,\qquad 4h^2v^3u=1,\qquad
             -2v^3+6v^2u^2=0 .
$$
由此 $v=4\eta u=3u^2$，$u=4\eta/3,\ v=16\eta^2/3$。

**在 $A$ 的根上比较。** $A$ 有 $a$ 个不同的根，因 $\eta h\ne0,\ 0<a<p$。在每个根处 $y=-1/\eta$，从而 $b=C-h/2=3h$。由 $AD=L$，这些根都使下式为零
$$
               135h^4-36eh^2x+24chx^2-16\lambda x^3 .
$$
然而该式常数项非零，因为 $p=14a-3>5$，而次数至多为三，小于 $a$。矛盾。于是 (61) 成立。这里使用次数共振的素数及指定赋值下的约化，未排除较大次数的全部支。

## A62　从二次项分离出新的次数界

**结论。** 保持相同的特征与约化条件，可以进一步得到
$$
 \begin{aligned}
               5s&\ge3l,\\
      h=0,\ \lambda\ne0&\ \Longrightarrow\ 5s\ge3l+2,\\
      h=\lambda=0&\ \Longrightarrow\ 5s\ge3l+t+1,\quad t=\operatorname{ord}_0 b .
 \end{aligned} \tag{62}
$$

**恒等式。** 记 $T=NA+xA'$，将 $E=C^4-L$ 按 $C$ 的次数分解为 $g_2 C^2+g_1 C+g_0$，其中
$$
 \begin{aligned}
   g_2&=3h^2/2+4ex,\\
   g_1&=-h^3-4ehx-8cx^2,\\
   g_0&=3h^4/16+eh^2x+4chx^2+16\lambda x^3 .
 \end{aligned}
$$
沿用 A61 的 $U,V$ 分解，此时将常数 $\gamma$ 恢复为多项式 $W$，仍有
$$
        WC^3=xAE'-TE+A^2(3A/2-3B).
$$
以 $4xAC'=W+TC$ 代入右边，按 $C$ 的次数整理，得
$$
 \begin{aligned}
   C^2 S&=C H+Q,\\
   S&=WC+3A^2-xAg_2'+Tg_2/2,\\
   H&=xAg_1'-3Tg_1/4+Wg_2/2,\\
   Q&=xAg_0'-Tg_0+Wg_1/4+3A^3/2
               +3A^2(h^2/4+2ex/3).
 \end{aligned}
$$
由于 $\deg W=2a-s\ge2$，故 $a+s+2\le3a$。又 $\deg g_i\le3-i$，于是
$$
 \begin{aligned}
      \deg(CH)&\le\max(a+s+2,2a+1)\le3a,\\
      \deg Q&\le\max(a+3,2a-s+2,3a,2a+1)=3a .
 \end{aligned}
$$
只要 $S\ne0$，就有
$$
              \operatorname{ord}_0 S\le\deg S\le 3a-2s=10s-6l .
$$

**原点的检验。** 若 $h\ne0$，直接代入 $W(0)=Nh^3/2$ 和 $T(0)=Nh^2$，得 $S(0)=(3+N/2)h^4=15h^4/4$，这里用 $2N=3$。本章 $p>5$，故 $S(0)\ne0$。这给出首个不等式。若还取等号，则 $S$ 必为常数。因 $A_1=C_1=W_1=0$，一次项为 $(2N-4)eh^2=-eh^2$，可知 $e=0$，由 (52) 又得 $\lambda=0$。

若 $h=0$，则 $e\ne0$，$C=b$ 且
$$
                    S=WC+3A^2+ex(2xA'-A).
$$
置 $k=\operatorname{ord}_0 A$。由 $D$ 在零处为单零及 $AD=L$，$\lambda\ne0$ 时 $k=2$，而 $\lambda=0$ 时 $k=2t$。这里 $c=0,\ t=\operatorname{ord}_0 b\ge2$。由定义，$WC$ 在原点的阶至少为 $k+2t$，而 $A^2$ 的阶为 $2k$。最后一项在 $x^{k+1}$ 处系数为 $e(2k-1)A_k$，因 $0<2k-1\le4s-1<p$ 而非零。故 $\operatorname{ord}_0 S=k+1$。将 $10s-6l\ge k+1$ 的偶性计入，即得 (62) 的两个加强式。

**参数九的一个分支。** 取 $j=9,\ l=10,\ p=37$。若 $s=6$，则 $5s=3l$，故 $h\ne0,\ e=\lambda=0$，$a=4,\ \deg W=2$，且 $S$ 为常数。将 $b,h$ 除以 $h$，$A,D$ 除以 $h^2$，$c$ 除以 $h^3$，于是 $h=1$。此时 $W,S$ 分别按原 $h$ 的负三次幂和负四次幂伸缩，(51) 不变。以下无需 $D$ 再首一。

依次在 $AD-L$、$3A-2xD'+3D-6B$、$S$ 中取 $x^i$ 系数，记 $v_i=(b_i,A_i,D_i)^{\mathsf t}$。对 $i=2,4$ 分别得到下列方程，第二组已代入第一组的解，因一次项全为零，均不涉及三次系数
$$
 \begin{aligned}
 \begin{pmatrix}-2&-1&1\\6&3&-1\\16&17&0\end{pmatrix} v_2
    &=-c\begin{pmatrix}8\\0\\0\end{pmatrix},\\
 \begin{pmatrix}-2&-1&1\\6&3&-5\\12&18&0\end{pmatrix} v_4
    &=-c^2\begin{pmatrix}4\\-13\\-1\end{pmatrix}.
 \end{aligned}
$$
行列式分别为 $36,26$，所以 $v_2=(-12,-17,-12)^{\mathsf t}c$，$v_4=(18,-14,18)^{\mathsf t}c^2$。由定义得 $W_4=12c^2$，但 $\deg W=2$，故 $c=0$，与 $A_4\ne0$ 矛盾。此处只排除约化次数六，仍有 $7,8,9$ 需考虑。

[符号核对程序](strict7.py) 校验上述恒等式、原点系数、模 $37$ 的两组方程和 A60、A61 的代数计算，并在有限整数范围内检查所用不等式。所有参数的推论仍由手证给出。
