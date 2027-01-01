# 把第三行的两个最低系数都归一

## G6878a　各次伸缩相互兼容

由 G6876，$P(w,0)=H_\infty+\alpha w^e$，$Q_z(w,0)=\beta_1 w^e$，$\alpha\beta_1\ne0$。记 $A$ 的首项系数为 $a\ne0$。选 $\omega^e=a$，把旧 $z$ 写成 $\omega z$，取新目标为
$$
             \frac{P(w,\omega z)-H_\infty}{\alpha},\qquad
                       \frac{Q(w,\omega z)}{\omega\beta_1}.
$$
在 $T$ 中除去 $a^2$，则新的 $A$ 首一，$C$ 仍至多一次。所有权、特征和有界性结论不变。仍记新目标为 $P,Q$。按中心行求归一面积常数，得到
$$
                       dP\wedge dQ=e w^{2e-1}dw\wedge dz .
$$

## G6878b　两个不变多项式

置 $s=z^e$，写 $P=P(w,s),\ Q=z R(w,s)$。旋转律使 $P,R$ 均为 $w,s$ 的多项式，且
$$
       P(w,0)=R(w,0)=w^e,\qquad
                    T=s^2+A(w)s+C(w) .
$$
以 $w,s$ 权 $1,-e\lambda$，两目标 $P,R$ 的最高权都是 $e$。本卷以下的 $P_w,P_s,R_w,R_s$ 都在这两个独立变量中计算。面积方程成为
$$
            P_w(R+e s R_s)-e s P_s R_w=e w^{2e-1}.
$$
