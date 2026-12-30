# 共同分支迫使每个平移量独立为零

## G4896a　有限段积分

在实部充分大的半平面，用指数型界逐项积分得
$$
           A_j(u)-P_j^\circ(u)=\int_0^\infty e^{-ut}\Psi_j(t)\,dt .
$$
令 $\mathcal B(u)=\sum_j v_j e^{-\delta_j u} A_j(u)$。由 G4895，所有平移均不超过二，因此
$$
 \mathcal B(u)=\sum_j v_j e^{-\delta_j u}P_j^\circ(u)
              +\int_0^2 e^{-ut}\sum_{\delta_j\le t}
                              v_j\Psi_j(t-\delta_j)\,dt .
$$
右边为整函数。$t$ 的有限跳跃不影响参数 $u$ 的解析性。记 $\mathcal T(u)=\sum_j v_j e^{-\delta_j u}T_j(u)$，它是单值亚纯函数。

## G4896b　用奇数重数判别

由 G4893，$\mathcal B^2=R_0\mathcal T^2$ 在右半平面成立，从而亚纯延拓到整个平面。G4862 给 $R_0$ 至少有一个重数为奇数的根。若 $\mathcal T$ 不恒为零，则在该根处比较阶数，左边偶、右边奇，矛盾。故 $\mathcal T=0$。

按不同的 $\delta$ 收集有理函数。若最小的非零组的平移量是 $\delta$，乘 $e^{\delta u}$ 后沿正实轴趋于无穷，其余组指数衰减，不能抵消这一非零有理函数的幂次主项。因此
$$
                    \sum_{\delta_j=\delta} v_j T_j=0
                           \qquad\text{对每个平移量 }\delta .
$$
