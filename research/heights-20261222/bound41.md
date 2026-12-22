# 横向总次数的第二个下界

## G1347a　整数递推

令 $C_0=0$，对 G1344 的参数置
$$
 \begin{aligned}
 C_i&=1+\frac{\sum_{j\le i}(e_j-1)R_j-d}{d_{i+1}}\\
    &=e_i C_{i-1}+(e_i-1)(s_i-1).
 \end{aligned}                                                \tag{1347}
$$
第二行由第一行相减得到。因 $\gcd(e_i,s_i)=1$，每个 $C_i$ 都是偶数。由 $C_1=(p-1)(q-1)$ 及 $s_i\ge q$ 归纳，
$$
                    C_i\ge (d/d_{i+1}-1)(q-1) .
$$
另有恒等式
$$
         \sum_{j\le i}(e_j-1)R_j
               =\frac{1}{d_{i+1}}\sum_{j\le i}(d_j-d_{j+1})m_j .
$$
将 (1344) 代入，或由 $i-1$ 推至 $i$ 即得。将右边再用于 $C_i$ 时，还须除一次 $d_{i+1}$。

## G1347b　应用于水平线

取 $U=P(X,1),V=Q(X,1)$，此时 $d=a$。由 G1335，末次下降必为 $d_\ell=h,\ m_\ell=1-a$。因 $h\ge2$ 且 $m_1=a'>0$，有 $\ell\ge2$。故 $h\mid A$，置
$$
           t_0=A/h=B/b_0\in\mathbb Z_{>0}.
$$
由 (1335)，末次之前的原始差阶和为 $h M_0$，所以
$$
 C_{\ell-1}=1+M_0/h-a/h=k+1,\qquad C_\ell=N .
$$
从而不取最小性也有
$$
 \boxed{\qquad k\ \text{为奇数},\qquad
             k+1\ge(p t_0-1)(q-1) .\qquad}                  \tag{1347a}
$$
