# 第二次取首面及严格下降

## G627a　不允许两个截距都大于一

现在 $e>1$，故 G626b 给
$$
        d=m j,\quad C_1=ae+m j\ge0,\quad
        C_1\equiv1\bmod m .
$$
于是 $C_1>0$。若 $e\mid j$，则 $j\ge0$ 时该幂已经在 G626b 消去，$j<0$ 时 $C_1\le(a-m)e<0$。故 $h=\gcd(e,j)<e$，并设 $n=e/h,\ p=j/h$。按 $\rho(W)=me,\ \rho(Q)=m j$ 取首部。与 G625b 相同的根计数给
$$
 \begin{aligned}
 w_*&\propto W^{ae}(Q^n-c W^p)^{mh},\\
 (J_2)_*&\propto W^{a(ae-1)/m}(Q^n-c W^p)^{ah}.
 \end{aligned}                                                \tag{627}
$$
这里 $p$ 可为负，$c\ne0$。首权 $me C_1$ 为正，$J_2$ 在倒置 $W$ 后整除 $w$ 的某个幂，故被除式的最高 $Q$ 次项仍须在首部。

代入 $W=A^m,\ Q=B_1/A^a$，取权 $(e,C_1)$，令
$$
                   R=B_1^n-c A^{C_1/h}.
$$
于是 $w_*\propto R^{mh}$，$(J_2)_*\propto A^{-a}R^{ah}$，且 $dW\wedge dQ=m A^a dA\wedge dB_1$。如 G625c，$\partial_Y$ 首部是 $R^{(a+1)h-1}$ 乘 $R$ 的 Hamilton 导子再乘非零常数。因 $W=A^m$ 关于 $Y$ 是多项式，$n>1$ 迫使 $C_1/h=1$。这给出了第二个真因子
$$
        \boxed{\quad C_1\mid e,\quad 1\le C_1<e<C,\quad
          e/C_1\equiv-2\bmod m,\quad j<0 .\quad}              \tag{627a}
$$

## G627b　核对进入下一步所需的每一个首系数

此时 $Q\sim T^{m j}$，所以
$$
     f\sim T^{m(e+2j)},\qquad S\sim T^{m C_1},
                    \qquad m(e+2j)=2C_1+e .
$$
确实 $WQ^2$ 的指数为正，$-b'Q$ 的指数为负。又 $T\sim w^{a/m}Y$，$K=-J_2 D(f)$，故 (626) 给出 (624) 左栏，只需把 $C$ 换成 $C_1$、$J_1$ 换成 $(C_1-1)/m$。具体地指数相加给
$$
 -ae+a(2C_1+e)=2aC_1,\qquad
 [a(1-ae)+a^2(2C_1+e)]/m=a(C_1-(C_1-1)/m).
$$
而固定一般 $S$ 让 $f\to\infty$ 时，$W\sim f^m/S^2,\ Q\sim S f^{-a}$。在 (627) 中须取纯 $W$ 的端点，分别为 $W^{C_1}$ 和 $W^{a(C_1-1)/m}$。理由是 $m j/e>-a$，故每一项 $W^iQ^k$ 的 $f$ 次数 $mi-ak$ 在 $k>0$ 时严格小于按 (627) 给出的端点上界。于是 $w\sim S^{-2C_1} f^{m C_1}$，$K\sim S^{-2a(C_1-1)/m} f^{a C_1}$。这证完 (624) 右栏及递推的闭合性。
