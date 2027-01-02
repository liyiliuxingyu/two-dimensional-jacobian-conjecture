# 混合系数的新下界

## G5011a　逐行配方

G5010 给出的和为以下各行上界之和，$a=a_i$，
$$
 \begin{aligned}
 &a\left(\tfrac72(t+a)+2(b-a)(1+4a)\right)\\
 &\quad =a\left(\tfrac72t+2b+(\tfrac32+8b)a-8a^2\right)\\
 &\quad \le a\left(1+\tfrac32t+\tfrac{121}{128}
                                          -8(a-\tfrac{11}{32})^2\right).
 \end{aligned}
$$
求和至多 $(249/128+3t/2)(1/2-t)\le249/256$。结合 G5009 和 $m_T>0$，逐系数有
$$
         0\le C+\tfrac43J(L)\le\tfrac{249}{256}L .
$$
另有 $0\le Q(L)\le L/6$，因为余集上三元标号的三阶矩之和至多 $8b^3/6\le1/6$。

## G5011b　按标号数归纳

空集至二元集上 $L,R$ 系数均为零。在当前标号集上 $J(R),Q(R)$ 只涉及较小集合的 $R$。若较小集合均满足 $0\le R\le4L/3$，则
$$
   0\le J(R)\le4J(L)/3,\qquad
   0\le Q(R)\le16Q(L)/9\le 8L/27.
$$
由 G5009 得 $7L/256\le R\le(1+8/27)L\le4L/3$，完成归纳。还原 $R$ 得 G5008。用 [G4943](../shift-relations-20261230/labelling79.md) 的标号代换还原，[G4942](../shift-relations-20261230/signproblem79.md) 的符号结论对 $d_i>0,\ \sum d_i\nu_i\le2$ 成立，允许某个 $d_i>1$。
