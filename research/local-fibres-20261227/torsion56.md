# 除子整除和函数开根之间恰差一个挠元

## G2963a　挠阶整除哪一个数

仍取 $N=W/\lambda$，记 $d'=\gcd(j,N)$。若 $s>v$，显然 $h_{\rm div}=h_\Psi=1$。若 $s=v$，则
$$
 h_{\rm div}=\gcd\left(\frac{|J_0|}{\phi_0},
              \left\{\frac{|J_i|}{\phi_i^*}\right\}_{i=1}^v\right),
 \qquad h_\Psi\mid h_{\rm div}\mid d'h_\Psi .                   \tag{2963}
$$
第一个式子由 G2925 和 G2960。为证末项，记 $h=h_{\rm div}$。则
$$
                   h\mid jM_i-N,\qquad h\mid jC_0'-b'N .
$$
相减给 $h$ 整除 $j(M_i-M_1)$ 和 $j(C_0'-b'M_1)$。用模 $h$ 下 $N\equiv jM_1$ 可把这两个式子的因子 $j$ 换成 $N$，再换成 $d'$。又 $h\mid N-jM_1$。由 G2961 至 G2962 的整幺模变换即得末项。

## G2963b　精确的解释

在光滑完备曲线 $C_*$ 的次数零除子类群中，取
$$
                 E=\frac{\operatorname{div}\Psi}{h_{\rm div}} .
$$
$[E]$ 的阶恰是 $h_{\rm div}/h_\Psi$。设阶为 $r$。因 $h_{\rm div}E$ 主，$r\mid h_{\rm div}$。$rE$ 是一个函数的除子，故 $\Psi$ 等于此函数的 $h_{\rm div}/r$ 次幂乘常数，常数可吸收。反过来 $h_\Psi$ 次幂的存在使 $(h_{\rm div}/h_\Psi)E$ 主，故 $r$ 又整除这个商。两边相合。特别 $d'=1$ 时两种判据等价。
