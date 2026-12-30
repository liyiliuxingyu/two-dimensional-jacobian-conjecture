# 将列上的系数变化写成微分

## G4590a　任意有限精度就够用

记 $\Theta=Y\,d/dY$，$L_1=\Theta D_1/D_1$。$w(L_1)\ge0$，因微分算子 $\Theta$ 逐项只乘整数。若要将参考列各项分别乘 $\beta(m)$ 再求和，除以 $X$ 后，在精度 $b$ 内为
$$
                   \frac{Q(-\Theta)D_1}{D_1},
 \qquad Q(T)\equiv\beta(T)\pmod{\pi^b}.
$$
这里误差的权至少 $b$，因为分子逐项误差的权至少 $w(X)+b$，然后才除以 $X$。即使 $X$ 有多个同权项，也由权的乘法性得到同样估计。可取 $Q$ 的所有非常数项系数被 $\pi$ 整除。

置 $R_j=\Theta^jD_1/D_1$，则
$$
             R_0=1,\qquad R_{j+1}=\Theta R_j+L_1 R_j .
$$
所以该近似是 $L_1$ 和它的各阶 $\Theta$ 导数的整系数多项式，这里的整指系数在 $\mathcal O$。若 $\beta$ 乘了 $N'-2m$ 等普通多项式，仍然成立，只需放弃非常数项有额外 $\pi$ 因子的要求。

## G4590b　对商求一次导数

记 $E=D/X-1$。由 G4589，每列的相对权依次至少是
$$
           b_*\sigma_j,\qquad 1-b_*\sigma_j,\qquad
                                     2-b_*\sigma_j .
$$
均严格为正，且第三种大于 $\mu_j$，因为 $(\pi-1-h)\sigma_j<1$。于是
$$
             \mathcal L(D)=-c+\pi L_1+\frac{\theta E}{1+E}.
$$
$E$ 可按上段代替，$\theta$ 作用在 $Y$ 的函数上为 $\pi\Theta$，在每个 Laurent 前因子上则乘其整数指数。求逆只需展开有限项，因为 $w(E)>0$。
