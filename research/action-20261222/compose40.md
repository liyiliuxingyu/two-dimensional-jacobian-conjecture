# 换一次幂级数以缩短计算

## G1328a　新幂的指数不再依赖总阶

在 (1327a) 中，把 $C$ 的变量写为 $v$。取常数项为一的级数 $G(t)$，满足
$$
                  v=tG(t)^{-1/c},\qquad C(v)=1/G(t).
$$
等价地 $t=v C(v)^{-1/c}$，可唯一反演。置 $n=j-i,\ \alpha=j/c-2i-1,\ \beta_i=1+ki/c$。以负一次系数表示系数提取，在上面的换元下
$$
 \begin{aligned}
 [v^n] C(v)^\alpha
    &=[t^n]G^{\beta_i}(1-tG'/(cG))\\
    &=\frac{2i+1-j/c}{\beta_i}[t^n]G^{\beta_i}.
 \end{aligned}                                               \tag{1328}
$$
因为 $\beta_i=n/c-\alpha$，且 $t(G^{\beta_i})'$ 的 $n$ 次系数是 $n[t^n]G^{\beta_i}$。代回，利用 $2i+1$ 为奇数，消去公共非零因子后为
$$
     \sum_{i=0}^j\frac{M_i}{B+2ik}
         \binom{2i+1-j/c}{2i+1}[t^{j-i}]G^{\beta_i}=0 .
                                                               \tag{1328a}
$$

## G1328b　还原最后的系数

当 $j\ne c$，第零项的乘子为 $M_0(1-j/c)/B$，其余项只用更早的 $G$ 系数。可取 $[t^c]G=0$，因为此项与 $c_c$ 相差一个符号及先前系数的多项式。最后置 $N=B-1$，同样换元有
$$
                 c_N=\frac{-c}{N-c}
                      [t^N]G^{N/c-1}.                        \tag{1328b}
$$
以上只用特征零等式。下面降到有限域时检查全部除数。
