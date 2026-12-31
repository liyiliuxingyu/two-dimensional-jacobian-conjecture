# 在五进数上同时放置各中心

## G5573a　选择一个共同的底域

G5571 的第二组等式乘 $c$ 后，按 G5572 全部系数都是代数数。只须对有限个代数数选同一个进入 $\overline{\mathbb Q}_5$ 的嵌入。以下 $v(5)=1$，横线表示剩余类。因 $5\nmid g$，不同的 $g$ 次单位根在剩余域中仍互异。对每个 $\omega$ 取唯一的 $\lambda\in\mu_g$ 满足 $\lambda^5=\omega^3$。

取有限非分歧扩张 $K_0/\mathbb Q_5$ 包含 $\mu_g$，并使其剩余域含每个非零 $\bar\lambda^4(\bar\lambda-1)$ 的全部四次根。可先取含所需剩余元的有限域，再提升生成元的首一不可约多项式，用简单根提升取得单位根。添 $\pi^4=5$，得 $K=K_0(\pi)$，值群为 $\tfrac14\mathbb Z$，剩余域不变。

## G5573b　首个距离

先取 $\omega^3\ne1$。任一根 $r$ 的剩余类为 $\bar\lambda$，因为五次式约化成 $(r-\bar\lambda)^5$。展开 $F_\omega(\lambda+x)$。常数项为 $5\lambda^5(1-\lambda)$，一次至四次的系数均被五整除，五次系数一。由最低赋值须至少出现两次，
$$
             v(r-\lambda)=1/5,\qquad
       \overline{(r-\lambda)^5/5}=\bar\lambda^5(\bar\lambda-1).
$$
故 $K(r)$ 的次数至少五，实际即五。该扩张全分歧，值群为 $\tfrac1{20}\mathbb Z$。
