# 一次归一和两个次数分支

## G4958a　消去二次搭档的自由项

令 $C=A/w$。由 G4957，$R=Cv/w$ 为多项式，因为 $Cv=Cr+3hD/w$ 在零处取零。又有
$$
    v/A=R/C^2,\qquad (v/A)'=-2wB/A^2,\qquad
            D=w^2(C'R-CR'/2).
$$
从 $U$ 中减去 $V$ 的常数倍可令 $\deg R\ne 2\deg C=4j-2$，这不改变 $B,p$。$D\ne0$ 保证 $R\ne0$。最后一式的首项不抵消，于是
$$
             z=\partial B=\deg R\ge0,\qquad \partial v=z+2-2j.
$$

## G4958b　重查首项比较

令 $\kappa=\partial p,\ f=\partial F'$。由 G4957 第五式 $\kappa+f=1+4z$。第三式中两个候选次数为 $2j-1+\kappa,\ 3j+f$，其和为 $5j+4z>2(1+2z)$。若 $\kappa\ne j$，第一个候选次数确实出现，所以两者必须相等。若 $\kappa=j$，则 $3j+f=2j+1+4z$ 仍超过右端次数，必须不超过 $3j-2$。得到两种情形
$$
 \begin{array}{lll}
 \mathrm{I}: &\kappa\ne j,\quad 2\kappa=j+2+4z,& f=2z-j/2,\\
 \mathrm{II}:&\kappa=j,\quad j\ge4z+3,& f=1+4z-j .
 \end{array}
$$
第一行要求 $j$ 偶。由于 $F$ 有理，$f\ne-1$，故第一行还须 $j\ne4z+2$。
