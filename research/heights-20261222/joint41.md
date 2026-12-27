# 两个目标首次不同的阶必定相同

## G1405a　变换行列式

记 $H_0=X^k(X+1)$。将 G1400 的 $P_\pm$ 对 $V$ 同样定义为 $Q_\pm$，将次数 $Bq$ 换为 $Bp$。于是
$$
                  P_\pm(X,0)=H_0^q,\qquad Q_\pm(X,0)=H_0^p.
$$
在 $x$ 不变时 $X=wx$，所以将 $R\partial_R$ 换元后，含 $X\partial_X$ 的两项相消。置
$$
 \mathcal K(P,Q)=Bp P_X Q-Bq P Q_X+w(P_w Q_X-P_X Q_w).
$$
由 (1324)，$\mathcal K(P_+,Q_+)=\kappa_0 w^{B(p+q)-1}D(1/w)$，负号图为 $-\kappa_0 w^{B(p+q)-1}D(\eta w)$。它们的 $w$ 阶都是 $B(p+q-1)+2$，严格大于 $Bp$。

## G1405b　比较线性部分

取两对差中较早的非零层 $n$，记 $A_n=[w^n](P_+-P_-)$，$F_n=[w^n](Q_+-Q_-)$。有 $n\le a<Bq$。只看 $\mathcal K$ 之差在 $w^n$ 的系数。此层每项只出现一次差，其余各因子只能用常数层。除以 $H_0^{q-1}$ 后得到
$$
 \begin{aligned}
  q\{BH_0 F_n'-(Bp-n)H_0' F_n\}
    =pH_0^{p-q}\{BH_0 A_n'-(Bq-n)H_0' A_n\} .
 \end{aligned}                                                \tag{1405}
$$
该等式未要求 $\eta=1$。对非平凡反演，只需两个行列式在本层仍为零。
