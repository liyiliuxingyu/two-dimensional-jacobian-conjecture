# 多个方向之间不能相互抵消

## G2995a　逐项非负的差

仍记 $a_+=b_+/\gcd(\beta_c,b_+)$。$a_i^+\mid a_+$ 由 $\beta_c\mid B_i^\circ$。在指定 $S$ 中有 $B_i^\circ/\beta_c$ 个第 $i$ 方向部分，其中带指定前缀的有 $L_i^+/L_+$ 个。第一项由 G2984a，第二项由同时对 $pB_i^\circ,pb_+$ 及 $p\beta_c$ 取同余。于是对 G2994 的各份相加，
$$
 \begin{aligned}
 \beta_c n_{\rm rem}
   &=\sum_{J_i>0}\left(K[i]-\frac{J_i}{a_+}\right)\\
   &=\sum_{J_i>0}\left(K[i]-\frac{J_i}{a_i^+}\right)
      +\sum_{J_i>0}J_i\left(\frac1{a_i^+}-\frac1{a_+}\right).
 \end{aligned}                                                 \tag{2995}
$$
两个和的每一项都非负。故 $K_c=J_*/a_+$ 要求所有正方向都达到自己的下界，且所有 $a_i^+=a_+$。反向也成立。

## G2995b　何时必有余下标号

若 $b_+\nmid\beta_c$ 而存在一个不再分裂的正方向，则 $a_i^+=1<a_+$，所以必有余下标号。更一般地，若两个正方向的 $\nu[i]$ 不同，结论仍成立。因为对于 $\rho\in\Lambda,\ \rho>l/B$，其分母整除 $b_+$，所以 $B_i^\circ\rho$ 是否为整数只依赖 $\gcd(b_+,B_i^\circ)$，从而只依赖 $a_i^+$。再用 G2992。
若所有 $a_i^+$ 一致，(2995) 中第一项仍需另行检验。
