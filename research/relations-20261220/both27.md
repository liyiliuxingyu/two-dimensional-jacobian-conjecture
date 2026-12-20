# 两个投影次数都由最高部读出

## G526a　低次条件的对称形式

假定 (523)。G523 至 G525 全部适用。对每个类用一个代表，定义
$$
           L_\Phi=\sum_i c_i s_{\Phi,i}/\delta_i,\qquad
           L_\Psi=\sum_i c_i s_{\Psi,i}/\delta_i .
$$
从 (519a)、(525a) 立即得
$$
 \begin{aligned}
   n/p&=a_*+L_\Phi,\qquad  n/q=b_*+L_\Psi,\\
   L_\Phi+L_\Psi&\le \sum_i c_i m_i/\delta_i=n/(pq).
 \end{aligned}                                                  \tag{526}
$$
若 $a_0<q$，则 $(q-1)n/(pq)\le a_*\le q-1$，即 $n\le pq$。若 $b_0<p$ 同理。结合 (523a)，两个非负整数 $a_0-a_*,b_0-b_*$ 的和至多 $n/(pq)$。若 $n<pq$ 它们均为零。若 $n=pq$，有 $a_*\ge q-1,\ b_*\ge p-1$。由 (523) 至少一个方向已用满一单位的损失，故另一方向无损失，两差仍为零。结论为
$$
                  n\le pq,\qquad a_0=a_*,\quad b_0=b_* .
                                                               \tag{526a}
$$
反过来，若所有组满足有界性且 $n<pq$，则 (523a) 已给出两个严格低次条件。没有有界性时不作此反推。

## G526b　两种根各消耗多少次数

由 G520b，每个类有单一根及 $\epsilon_i\in\{0,1\}$。所以
$$
 \begin{aligned}
        n-p a_0&=\sum_{\epsilon_i=1} c_i p/\delta_i ,\\
        n-q b_0&=\sum_{\epsilon_i=0} c_i q/\delta_i .
 \end{aligned}                                                  \tag{526b}
$$
各非零加项本身是正整数，见 G521b。若 $n=pq$ 且 $a_0<q$，则 $L_\Phi=1,\ L_\Psi=0$，每个类都满足 $m_i=1,\epsilon_i=1$。若 $b_0<p$，两类指标交换。

结合 G511 的逐根计数，(526a) 还有一个结论。在一般 $U=s$ 上，所有 $W\ne0$ 的 $\Phi$ 根贡献的 $H$ 总极阶为
$$
        \sum_\alpha(qm_\alpha-s_{\Phi,\alpha})\lambda_\alpha
                   =h\sum_i c_i a_i=h a_0 .
$$
这已是全部极阶。因此 $W=0$ 的 $\Phi$ 根上 $H$ 必有限，不能再有较低阶的极点。该极限与 $s$ 无关，见 G512b。一般 $V=v$ 同理。利用 G512b 的差估计，同一极根上这一有限性还适用于每个固定的特殊底值。
