# 指定循环商的树判据及分拆化简

## A17　将额外旋转一并纳入 A14

仍在 A14 的光滑源解析问题中。固定 $\ell\ge1$ 与 $h$，$\gcd(h,\ell)=1$，记 $\xi=\exp(2\pi\mathrm i/\ell)$。要求给定边界标记下 $f,g$ 对作用
$$
                    (z,y)\longmapsto(\xi z,\xi^h y)
$$
均不变。包括 $\ell=1$ 的普通情形。附加两个算术条件
$$
                  \ell\mid m,\qquad \ell\mid e+h .
$$
保留 A14 的条件一、二，将条件三改为有一个保树、标号和分裂阶的自同构 $\delta$ 满足
$$
 b_{\delta v,\delta i}=
    \exp\!\left(2\pi\mathrm i\,\frac{\lambda_v-h}{\ell}\right)b_{v,i}.
                  \tag{17.1}
$$
则这些条件是指定作用下的充要条件。普通绕行由 $\delta^\ell$ 给出。A15 和 A16 可原样用于这个版本，只须把周期 $a$ 理解为 $\delta$ 的节点轨道长度，改用
$$
                  k=\operatorname{den}\big(a(\lambda_v-h)/\ell\big).
$$
阶 $\lambda_v$ 本身以及计算它的接触公式不变。本章与 A14 一样是手证。

**必要性。** 边界的本原标记要求 $\xi^{hm}=1$，雅可比行列式的变换比较首项给 $\xi^{e+h}=1$。取分裂阶的公共分母 $N$，必要时再扩大到所有根的公共 Puiseux 分母。写 $z=t^N,\ \eta=\exp(2\pi\mathrm i/(N\ell))$。若根为 $r_i(t)$，则 $\xi^{-h}r_i(\eta t)$ 仍是根。这给叶置换 $\delta$，保持接触树。减去各簇叶子平均值后，首系数的变化正是 (17.1)。这是把底转过一圈的 $\ell$ 分之一再逆转边界坐标所得的置换。

**充分性。** 在 A14 的参数构造上使用
$$
             (Rb)_{\delta v,\delta i}=\xi^{-h}\eta^{N\lambda_v}b_{v,i}.
$$
有 $r_{\delta i}(t,Rb)=\xi^{-h}r_i(\eta t,b)$，故在固定的积分圆上
$$
 \begin{aligned}
  f(\xi^{-h}y,t,Rb)&=\xi^{-hM} f(y,\eta t,b)=f(y,\eta t,b),\\
  Q(\xi^{-h}y,t,Rb)&=Q(y,\eta t,b).
 \end{aligned}
$$
第二式使用 $\ell\mid m$，使 $t=0$ 处的选根 $y^m$ 不变。检验多项式 $W$ 是首一的 $M-2$ 次齐次根积的加权和，将各根和变量同时乘 $\xi^{-h}$ 会给出因子 $\xi^{-h(M-2)}$。连同微分，固定圆积分因此满足
$$
 \mathcal I(W_{\delta v,\delta i,\delta j})(t,Rb)
       =\xi^h\mathcal I(W_{v,ij})(\eta t,b) .
$$
除以 $t^{Ne}$ 后右侧多出的因子为 $\xi^{h+e}=1$。故 (14.3) 的正规化方程仍等变。根据 (17.1) 在同一 $\delta$ 轨道上选相同伸缩倍数。按 A14 的唯一性以及改变参考孩子的论证，解析参数解满足 $b(t)=Rb(\eta t)$。

代回得到 $f(\xi^h y,\eta t)=f(y,t)$，连用 $\ell$ 次即知系数下降到 $z=t^N$。在原坐标中 $f(\xi z,\xi^h y)=f(z,y)$。固定圆上的 $Q$ 也不变，故 C8 取到 $z^{e-1}$ 的截断解 $g$ 不变。这完成下降。A15 的单面旋转只涉及节点返回时的乘子，它现在恰为 $\exp(2\pi\mathrm i a(\lambda_v-h)/\ell)$，仍为本原 $k$ 次单位根，故其构造和 A16 的递归合成都适用。

## 返回周期的自动约束

采用 A15 的 $p/q=\beta_v,\ n=s_v p/q$。只要已核 A14 条件一及每个节点的孩子轨道形状，就自动有 $k\mid n-1$，这不要求已解出位置参数。令
$$
  T_v=s_v\lambda_v+\sum_{u\prec v} S_u\lambda_u .
$$
此处 $u\prec v$ 遍历严格祖先，$S_u$ 为在 $u$ 处除通往 $v$ 的孩子外全部兄弟大小之和。对这些兄弟，$\beta_v$ 乘它的大小为整数，因为 $c_v<c_u$。再令 $a$ 为 $v$ 的轨长。$\delta^a$ 固定每一个祖先及通往 $v$ 的孩子。对每个 $u$，若 $a(\lambda_u-h)/\ell$ 非整数，则在 $\delta^a$ 的孩子置换中，通往 $v$ 的那个孩子必须是唯一不动者，所有其他孩子的轨道长度均为该分数的分母。事实上 $a$ 是祖先轨长的倍数，对祖先的返回置换取相应幂即得。因为同一轨道内大小相等，两种情形都有
$$
                 \beta_v S_u\,a(\lambda_u-h)/\ell\in\mathbb Z.
$$
利用 $\beta_v T_v-\lambda_v=e$ 以及 $M=s_v+\sum S_u$，得
$$
 (n-1)\frac{a(\lambda_v-h)}{\ell}
     =\frac{a(e+h-\beta_v hM)}{\ell}
       -\sum_{u\prec v}\beta_v S_u\,\frac{a(\lambda_u-h)}{\ell}
          \in\mathbb Z .
$$
第一项为整数是因为 $\beta_v M=(r+c_v)m$。这证明所需整除。

## 加权树检验可化为一个非整除条件

为免与作用阶 $\ell$ 混淆，本节记孩子数为 $l$。用 A15 的 $d=ps_v-ql=q(n-l)$。在轨道形状及 $k\mid n-1$ 已满足时，A15 商表所需整除均自动成立。若有唯一不动孩子，记其大小为 $h_0$，则 $s_v\equiv h_0\bmod k$，故 $ph_0-q\equiv q(n-1)\equiv0\bmod k$。若 $k>1$ 且无不动孩子，则 $k\mid s_v$ 及 $k\mid qn$，结合 $\gcd(k,n)=1$ 得 $k\mid q$。复制的项数由 $n\equiv1\bmod k$ 与 $l$ 的轨道计数立即得到。

在此基础上，(15.1) 等价于
$$
              \exists i,\quad q\nmid h_i . \tag{17.2}
$$
事实上，$p>2q$ 给出 $n>2s_v\ge2l$。商表第一行始终有未缩小的 $q$ 项。无不动孩子时 $k\le l$，故 $n-l-1\ge l\ge k$。有不动孩子时 $n-l>l\ge k$。$k=1$ 时直接可见。于是商表总公因数 $u$ 整除 $q$。

若满足 (17.2)，至少有一项未被 $k$ 除过的 $ph_i-q$ 不是 $q$ 的倍数。唯一可能被除过的孩子不可能是唯一违反整除者，因为 $q\mid s_v=\sum h_i$。故 $u<q$，从而 $u\le q/2$，给出
$$
                      (n-1)u\le q(n-1)/2<q(n-l)=d .
$$
反之，若 $q$ 整除每个 $h_i$，则 $k>1$ 而无不动孩子不可能，因为那会有 $k\mid s_v/q$，进而 $k\mid n$。有唯一不动孩子时 $s_v/q\equiv h_0/q\bmod k$，故 $(ph_0-q)/k$ 仍为 $q$ 的倍数。连同 $k=1$ 情形，均得 $u=q$，由 $l\ge2$ 知 (15.1) 失败。

这也解释了 A6 中必须出现非有理幂的原因。所有根重数都被 $q$ 整除，恰使 $F_v^{\beta_v}$ 有理。在此情形 $P_v=F_v^{\beta_v}$ 在所有孩子位置取零，不可能给出非零斜率。
