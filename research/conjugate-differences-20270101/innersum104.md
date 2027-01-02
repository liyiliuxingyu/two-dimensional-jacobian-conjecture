# 最近的若干单位不能一起降得太低

## G6957a　同一高度的两侧各有多少单位

令 $d_0=\max_{b\in Q}\delta_b$。有 $0\le d_0<\delta_i\le\Delta$。若 $0<s<d_0$ 且未遇到分裂点，则所有 $\delta_b<s$ 的单位都在 $Q$ 内，数目为 $M(s)$。还要在 G6956b 的积分中计入该处的单位恰有 $K-M(s)$ 个。把有限求和与分段常数函数的积分交换得到
$$
 \begin{aligned}
   (K-2)\sum_{b\in Q}(E_j-E_b)_+
      &\le\int_0^{d_0}(M(s)-1)(K-M(s))\,ds\\
      &\le\frac{(K-1)^2}4\,\Delta .
 \end{aligned}
$$
后一步因两个因子之和为 $K-1$。若 $d_0=0$，积分为零，不需选择正长度的斜率区间。

## G6957b　得到一段可供比较的净高度

对 $b\in Q$ 置 $h_b=\min(E_b,E_j)-H_*\ge0$。因 $E_j-H_*=\Delta$，
$$
         \sum_{b\in Q}h_b
          \ge \left(K-\frac{(K-1)^2}{4(K-2)}\right)\Delta
          \ge \frac{11K}{15}\Delta .
$$
最后一步乘以 $60(K-2)$ 后只需 $16K(K-2)-15(K-1)^2\ge0$。写 $l=K-6\ge0$，差为 $l^2+10l+9$。每个单位按实际根数还要乘 $u$，而各个 $h_b$ 已按底变量归一。
