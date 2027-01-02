# 每次只需一个二元线性方程组

## G5174a　下降一次时的系数

记 $A_i,h_i$ 为原多项式升幂系数，$B_{d,i}$ 为 $B^d$ 的 $w^{dz-i}$ 系数，负下标取零。置
$$
 \begin{aligned}
 E_i={}&6B_{2,i-4}
   -\sum_{k=1}^{\min(i,3)}(2i-4z-3k)A_{4-k}p_{i-k}\\
       &\hspace{20mm} -3\sum_{k=1}^{\min(i,5)} h_{6-k}q_{i-k},\\
 H_i={}&B_{4,i}-\sum_{k=1}^{i-1}p_k q_{i-k}.
 \end{aligned}
$$
第一式中 $A_{4-k}$ 乘 $p_{i-k}$ 的系数来自 $(4-k)-2(2z+2-i+k)$。于是
$$
     \begin{pmatrix}144(2i-4z)&3\cdot18432\\q_0&p_0\end{pmatrix}
             \binom{p_i}{q_i}=\binom{E_i}{H_i}.
$$

## G5174b　行列式的零点远在所需范围以外

由 $96q_0=zp_0$，行列式为
$$
                   144(2i-8z)p_0\ne0\qquad(1\le i<2z).
$$
所以这一段递推唯一。除数只依赖整数、非零的 $\beta$ 和选定的 $\alpha$，无需倒置未知系数的多项式。在 $z=3,4$ 时，$\alpha^2$ 分别为 $32,24$，都生成二次扩域。下文在 $\mathbb Q[\alpha]$ 中运算，每次按 $\alpha^2=96/z$ 约分。

[LeadingQuartic.lean](LeadingQuartic.lean) 核对两首项、行列式、克拉默法则、若干范围和 G5171 三列的独立性。见[公理输出](leadingquarticlean.log)。
