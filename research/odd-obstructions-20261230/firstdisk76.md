# 取使平方项刚好整的尺度

## G4690a　先选定变量

记 $b=B/\sqrt{2}$，这是本卷的单变量多项式。可任取 $\alpha\ne0$ 并同时替换
$$
      w\mapsto\alpha w,\quad b\mapsto\sqrt\alpha\,b(\alpha w),
      \quad p\mapsto p(\alpha w),\quad c\mapsto\alpha c .
$$
准确地说后三个式子给出新未知量，方程仍以 $w$ 为变量。由 $X=wB^2$ 可直接核对。设原系数为 $b_j$，取
$$
                 \nu(\alpha)=\max_{b_j\ne0}
                       \frac{-\nu(b_j)}{j+1/2}.
$$
于是新 $b$ 整且约化非零。此处放开首一条件，次数与非零常数的限制不变。

## G4690b　消去表面的分母

将新未知量仍用旧字母表示，置
$$
    P=-p/4,\quad z=wb^2,\quad Z=z/2,\quad r=wb\,\theta b.
$$
有 $X=4Z,\ \theta z=z+2r$，且 $z,r$ 整。G4688 等价于
$$
       P(P-1+6Z-2\theta P)+3Z^2-3Z+3cw=0 .
$$
此时 $Z$ 可能有分母二。下一步需同时平移 $P$。
