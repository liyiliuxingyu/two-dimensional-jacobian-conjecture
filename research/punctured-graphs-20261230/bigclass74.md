# 一组同时例外中的无界分离

## G4603a　高位可以任意延长

取 $\pi\equiv1\bmod4$，$\pi\ge5$，$r\ge1$，令
$$
                      n=(\pi^r-1)/2+2b\pi^{r+1},
                               \qquad b\ge0 .
$$
此时 $l=r$，前 $r$ 位都是偶数 $g$，第 $r$ 位是零，$N_{r+1}=2b$。所以所有 $0\le j\le r$ 的 $\eta_{j+1}=0$，这些位上没有第二族。第 $r$ 位也没有第一族。

对 G4584 的参数，若 $\bar v=-\bar u$，则 G4599 排除了更高位，G4602 排除了其余全部第一族。因此
$$
                    \gcd_{\mathbb Q[X]}(H_M(A,C;X),H_M(A',C;X))=1 .
$$
这里 $M=n/2$，且 $M\bmod\pi=(\pi-1)/4>0$，不是 [G4475](../digit-edges-20261230/allmultiples73.md) 的下标整除条件。对每个固定的 $\pi,r$，乘数 $b$ 无上界。

## G4603b　回代到一次判别式

取 [G4351](../quartic-support-20261230/shiftsetup71.md) 中的
$$
    q=5,\quad a=5,\quad h=391+450j,\quad p=27h,\quad
              n=11h+1=4302+4950j,\qquad j\ge0 .
$$
则 $p\equiv2\bmod5$。对层指标四，$\alpha'=(p+1)/5$ 非整数。$n\equiv2\bmod50$，且 $5A=(5+h)/2,\ 5A'=5A-1$ 的余数分别为三、二。由上段 $\pi=5,\ r=1$，该层的两列可逆，见 [G4270](../axis-contact-20261230/latesystem70.md)。

还满足 [G3904](../volume-form-20261230/numerator66.md) 的 $m=11,\ k=9,\ \ell=1$ 数值要求，$9\mid n$。这里仅将分离定理代入一组整数，不能据此断言实际曲面能实现这些参数，亦未检查第五层相容性。
