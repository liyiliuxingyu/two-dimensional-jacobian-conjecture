# 原点的一次项强迫四次项

## G4037a　检查两个外积

在第三张图有
$$
 \begin{aligned}
    \eta&=c_{20}S\,dS\wedge dT_1,\qquad
    x=S+C S^3T_1-\alpha/S-\delta,\\
    \omega&=c_{21}L(S,T_1)\,dS\wedge dT_1,\qquad
             L(S,T_1)=S^2+C S^4T_1-\alpha-\delta S .
 \end{aligned}
$$
首式来自 $da\wedge db=-C S\,dS\wedge dT_1$。由 $m=1$ 得第二行。取 $D_-=U-U^\iota$，则
$$
             \operatorname{Jac}(V,D_-)
                      =c_{21}\big(L(S,T_1)+L(T_1,S)\big).
$$
这个多项式次数五，常数项非零。故 $V,D_-$ 在原点都具有非零一次部分。

## G4037b　沿补线消极项

任取 $f\in\mathcal O(Z)$，写成 $S^iT_1^j$ 的线性组合。在 $a=0$ 的一般点代入
$$
                    S=1/a,\qquad T_1=C^{-1}a^2(ab-1).
$$
若总次数不超过三，则除纯 $S,S^2,S^3$ 外的所有单项式都有 $2j-i\ge0$。因此正则性使这三个系数全为零。在 $a'=0$ 同理，纯 $T_1$ 的系数也消失。所以具有非零一次部分的函数总次数至少四。对上面的两函数有
$$
                      d_v=\deg V\ge4,\qquad d_-=\deg D_-\ge4 .
$$
