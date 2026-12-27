# 整个自参数图的单值和交数

## G1973a　每支都被商群保持

G1971–1972 的每条普通支都被阶 $j$ 的群保持。对第一批取 $h=n$，其余取对应的 $h(\xi)$。作用生成元为 $(z,v)\mapsto(\zeta z,\zeta^{-e}v)$，$\zeta$ 为本原 $j$ 次单位根。因 $j\mid m$，$(a_h,j)=1$，可取 $\eta^j=1$ 使 $\eta^{a_h}=\zeta$。由 $e a_h=b_h(m(r+h)-1)$ 得 $\eta^{b_h}=\zeta^{-e}$。

将 $T^{1/(m b_h)}$ 乘 $\eta$，对第二批恰给 $z,v$ 两首项上同样的作用。第一批是在缩放后的 $(Z,W)$ 上给出相同变换，即使 $W=0$ 也如此。由各自解的唯一性得到保持性。穿孔支上群作用自由，所以商中每条仍给不同一支，其局部次数和有理交数分别为
$$
                     k=\frac{m b_h}{j},\qquad
                     I=\frac{a_h}{j}.                         \tag{1973}
$$
后一式用 $z^j$ 在上方支有阶 $j a_h$。这也给 G1968 中每个这样的 $\lambda_i=1$。

## G1973b　分歧总数和另一种核对

记全部普通提升对参数线的有限局部分歧贡献为 $\mathcal R$。则
$$
 \begin{aligned}
 \mathcal R
   &=F(mb/j-1)+\sum_{\xi^d=1,\ \xi\ne1}g_{h(\xi)}(m b_{h(\xi)}/j-1)\\
   &=(\mu-em)/j-F-\sum_{\xi^d=1,\ \xi\ne1}g_{h(\xi)} .          \tag{1973a}
 \end{aligned}
$$
独立核对有理交数。乘 $j$ 后的总和为
$$
 \begin{aligned}
 a F+\sum_{\xi\ne1} g_{h(\xi)}a_{h(\xi)}
     &=m rn-D_n +m\sum_{\xi\ne1}(h(\xi)-n)\\
     &=2m\delta_{\rm br}-m+1 .
 \end{aligned}                                                \tag{1973b}
$$
由 [G381a](../ramification-20261220/polar22.md)，本支的 $2\delta_{\rm br}+r-1$ 是 $Y(T)-Y(\xi T)$ 对全部非平凡 $r$ 次根的阶数和。其中不满足 $\xi^d=1$ 的各项均为 $n$，故第二式成立。除以 $j$ 得到 G381b。分歧数 (1973a) 则多用了实际支数，单靠这个总交数无法恢复。

事实上 $F>0$。写 $r=d r_0,n=d n_0$，由 $n_0>r_0\ge2$ 得 $r_0 n_0-r_0-n_0\ge1$，故 $aF=m(rn-d(r+n))+d>0$。所以本点全部普通支不分歧，当且仅当
$$
              m=j,\qquad e\mid m(r+n_i)-1\quad
                                  \text{对每个特征指数 }n_i .
$$
在 $j=m=1$ 的情形即 $n_i\equiv 1-r\pmod e$。
