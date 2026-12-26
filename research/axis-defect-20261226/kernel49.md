# 交长之差不等于比较映射的核长

## G2048a　有限维空间中的两个子空间

回到 G2022–2026 的一般分块，允许多支目标。记 $D=A'/A$，令 $P_U,P_V\subset D$ 分别为 $J'_U,J'_V$ 的像。由 G2025，
$$
       \dim P_U=\sum_i c_i d_{U,i}-\rho_U,\qquad
       D/P_V\simeq R_U/A_U .
$$
后一式由投影的核为 $J'_V$。定义自然比较映射
$$
              \psi:A/(J_U+J_V)\longrightarrow A'/(J'_U+J'_V).
$$
则
$$
  \ker\psi\simeq P_U\cap P_V,\qquad
  \operatorname{coker}\psi\simeq D/(P_U+P_V).                \tag{2048}
$$
事实上一个核元写成 $j'_U+j'_V\in A$ 后，取 $j'_U$ 在 $D$ 中的像。改变代表无影响，像为零恰当两项分别属于 $A$，此时原来的核元为零。任取交中的类，将其两个支撑不同的代表相减就恢复原像。余核同构直接取商。特别
$$
              L(U)=\dim(P_U\cap P_V)-\operatorname{codim}_D(P_U+P_V).
$$
这与 G2031 相容，却不能把 $L(U)$ 直接解释为前一项。

## G2048b　比较映射可不满

取 G1966 中 $e=2,\ r\ge3$，分成双轴与全部普通支。图上相交的环为
$$
      \mathbb C[[v,t]]/\big((v-t)^2,\ \prod_\lambda(v-v_\lambda(t))\big).
$$
两个生成元都至少二阶，所以余切空间由 $v,t$ 的类给出两维。原平面坐标可取 $v,x$，它们的像为 $v,t^r$，只能给出一个线性方向。因此 $\psi$ 不满，先取交再扩张底环的简单满射论证失效。G2026 中挠元的正合列使用的是单块的余核。
