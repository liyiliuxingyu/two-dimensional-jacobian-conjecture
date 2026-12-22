# 两个有序子树的递推

## G1121a　指定根边

用 $x,y$ 标记黑、白顶点。切开权为 $a$ 的根边。记以黑端为顶的半树级数为 $B_a$，白端为顶的为 $W_a$。两端都把切断权计入自身的权和，$1\le a\le\min(k,r)$。根边给出其余边的线性顺序，故
$$
 \begin{aligned}
        B_a&=x[t^{k-a}](1-\sum_i W_i t^i)^{-1},\\
        W_a&=y[t^{r-a}](1-\sum_i B_i t^i)^{-1},\\
        D_H&=[x^{rd}y^{kd}]\sum_a B_a W_a .                 \tag{1121}
 \end{aligned}
$$
各级数常数项为零，按顶点总数逐项唯一。每种同构类恰分解一次，反向拼合不另加边标签。前两式的指数不涉未出现的负权。

## G1121b　特别取二和三

当 $r=2,k=3$，
$$
        W_2=y,\quad W_1=y B_1,\quad
        B_2=xW_1,\quad B_1=x(W_2+W_1^2).
$$
置 $u=x^2 y^3$，令 $C=1+u C^2$，则 $B_1=xy C$，$\sum B_i W_i=u(C^2+C)$。因此
$$
           \boxed{\quad D_H=C_d+C_{d-1},\qquad
                   C_j=\frac1{j+1}\binom{2j}{j} .\quad}       \tag{1121a}
$$
这里 $C_j$ 表示 Catalan 数，按 $C=(1-\sqrt{1-4u})/(2u)$ 展开即得，与 G1091 的多项式记号分开。对于 $d=2,3,4$ 各得 $3,7,19$。
