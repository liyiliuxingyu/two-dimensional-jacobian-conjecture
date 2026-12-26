# 素数次幂中的两个例外形状

## G1722a　三次及更高素数次

仍设 $G$ 无重根，$h$ 为素数。若 $h\ge3$，则
$$
                t_\alpha(e-1)\le e(h_\alpha+\mu_\alpha/20).
                                                               \tag{1722}
$$
确实 $\rho\le d$，$\lambda\ge h$。按 (1721)、(1721a)，只须证明
$$
           20(1-h/\Lambda)\le(h-1)(\Lambda-1/d).
$$
乘 $\Lambda$ 后右减左至少为
$$
        2\Lambda^2-21\Lambda+60+
                       (h-3)(\Lambda^2-\Lambda/2+20)>0 .
$$
第一个二次式的判别式为 $-39$，第二个亦恒正。这里用了 $d\ge2$。某个根满足 (1722)，意味着它不需要 G1716 的额外项，并非说单独的局部解不存在。

## G1722b　平方

若 $h=2$ 且 $\rho\le d/2$，则 (1722) 同样成立。此时 $\max(1,\rho)\le d/2$，而 $\mu_\alpha\ge d(\Lambda-1)$。只须检查
$$
          20(1/2-2/\Lambda)\le\Lambda-1 ,
$$
即 $\Lambda^2-11\Lambda+40\ge0$，判别式为 $-39$。

故在 $h$ 为素数且 $G$ 无重根时，若 (1722) 失效，则 $h=2,\ r/b>d/2$。由 G1718b 有 $b=1$，$r=d$ 或 $d-1$。由于 $G$ 首一、无重根且次高项为零，只能有
$$
       G=X^d+u\qquad\text{或}\qquad G=X^d+uX,
                                     \quad u\ne0 .             \tag{1722a}
$$
第二种需 $d\ge3$。这两种输入的 $G$ 仍是非常数多项式。
