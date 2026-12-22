# 三进系数的精确赋值

## G1775a　选取两个偏移

取 $r=1,2$ 中任意一个，令 $q=2/r$。本节 $q$ 只表示这个因子。取正整数 $m,e,u$，$3\nmid m$，置
$$
 \begin{gathered}
    D=3^u,\qquad n=qm3^e-D+1,\\
    J_r=\nu_3\binom{(6+q)m-1}{qm-1},\qquad k=e-u+J_r .
 \end{gathered}
$$
若 $e-u\ge2$ 且 $D\ge70k$，则
$$
                     \boxed{\quad\nu_3([s^n] f_r)=k.\quad}   \tag{1775}
$$

用 G1774 模 $3^{k+1}$ 的 $F W$，写其 Laurent 表为 $\sum_h b_h w^h$。留数换元给
$$
 [s^n]f_r=[z^n]F W w^{-3rn},\qquad
          h-3rn=J-M,\quad J=3r(D-1)+h,\quad M=6m3^e.
$$
因 $|h|\le66k<D$，有 $0\le J<(3r+1)D$，$n>J$。

## G1775b　大二项式的赋值与单位部分

对 $\binom Jj$ 的每一项，令 $b=D-1+j,\ l=n-j=qm3^e-b$。则 $0<b<(3r+2)D<3^e$。如 G1762a，展开大二项式，
$$
       \binom{M+l-1}l=\frac M l\binom{(6+q)m-1}{qm-1}U_l ,
                     \qquad U_l\equiv1\pmod3 .
$$
这里的乘积取出 $3^e$ 的所有倍数，余下每个 $(M+i)/i$ 均为一模三。故赋值为 $e+1-\nu_3(b)+J_r$，最低可能为 $k$，只在 $b=3D$ 或 $6D$ 出现。
