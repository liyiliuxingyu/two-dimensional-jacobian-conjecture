# 直接从实际展开得到边上的亚纯函数

## G2924a　取有限阶系数

在一张首面连通部分上选取 G2923 的 $D^{>l}$。存在亚纯函数
$$
          \Psi(t,z)=\lim_{\varepsilon\to0}
                              \varepsilon^j(\Omega-D^{>l}) .   \tag{2924}
$$
这里在实际单根提升上计算 $\Omega$，$z$ 表示剩余根。先在环面紧集上证明。由 G2915 和 G2922，括号的量级是 $O(|Y|^l)=O(|\varepsilon|^{-j})$。另一方面，以 $t$ 固定求提升的 $z(\varepsilon)$，在 $\varepsilon=0$ 附近是收敛幂级数，各系数由简单根递推，都是 $t,z$ 的有理函数。故 $\Omega$ 是有限极部的收敛 Laurent 级数，选定的各减项均严格高于 $Y^l$。在共同开根后，负次项因有界性全部消失。常数项就是 $\Omega$ 的 $\varepsilon^{-j}$ 系数，为有理函数，因而可延拓到光滑完备模型。收敛在各紧集上一致。

## G2924b　循环特征

若 $\rho^{pW}=1$，同时把 $\varepsilon,z(\varepsilon)$ 乘 $\rho$，则 $\xi$ 乘 $\rho^{-K}$，$\eta$ 乘 $\rho^R$，原点坐标及 $U,V$ 不变，且仍是相应剩余根的唯一提升。比较 $\varepsilon^{-j}$ 系数，得
$$
              \Psi(t,\rho z)=\rho^j\Psi(t,z),\qquad
                         \Psi=z^j f_*(t)
$$
其中 $f_*$ 是有理函数。末式可把 $\Psi/z^j$ 对同一 $t$ 的全部 $pW$ 个根取平均，因其相等而成立，不要求整个曲线连通。G2922 的微分式则给
$$
              d\Psi=-\frac{1}{pW}t^{b_0-a_0}z^j\frac{dt}{t}.   \tag{2924a}
$$
这避免了在分裂边上另选一个未固定的积分常数。
