# 一般纤维上分块，整数格中取像

## G2024a　分块的定义和秩

以下下标 $K$ 表示张量 $K$。$x$ 在 $A$ 上不是零因子，也在 $A_U,A_V$ 上不是零因子，因为 $F$ 与 $\Phi$ 无公共因子。$A_K=A'_K$，而 $U,V$ 的交长有限，所以
$$
               A_K=L_U\times L_V,\qquad L_U=(A_U)_K,\quad L_V=(A_V)_K.
$$
在 $L_U$ 内令
$$
       R_U=\operatorname{im}(A'\longrightarrow L_U)=C A_U,\qquad
       \rho_U=\ell(R_U/A_U),\qquad
       d_{U,i}=\dim_{\mathbb C((t_i))}(L_U)_i .
$$
$R_U$ 是 $C_i$ 上秩 $d_{U,i}$ 的自由格的直积，可有零秩的因子。对 $V$ 同样定义。每一目标支上 $d_{U,i}+d_{V,i}=\mu$。若只计算约化支数，就可能得不到此秩。

## G2024b　支撑在一块的两个理想

在 $A_K$ 中，将支撑只在第一块的元素等同于其第一坐标。置
$$
        J_U=A\cap L_U=V A_U,\qquad J'_U=A'\cap L_U .
$$
第一式由 $A\to A_V$ 的核得到。组装两块分别有
$$
 \begin{aligned}
      A_U/J_U&\cong A_V/J_V\cong A/(J_U+J_V),\\
      R_U/J'_U&\cong R_V/J'_V\cong A'/(J'_U+J'_V).
 \end{aligned}
$$
上排的长度是 $I$，下排的长度即 $\tau$。这里删去一块的理想从整个一般纤维直积取核，已作饱和。一般不能把 $J'_U$ 简单换为 $V R_U$。

将 $A$ 和 $A'$ 分别嵌入各自两块的直和，取余长差，即得
$$
           \rho_U+\rho_V=\mu\delta-I+\tau .                    \tag{2024}
$$
以下要把这条式子拆成两条。
