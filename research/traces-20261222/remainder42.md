# 六个相容条件

## G1462a　归一化不会损失见证

在 G1454b 的归一化下，写 $H(bx)=H_0\widehat H(x)$，置 $\widehat A=A,\ \widehat B=B/b,\ \widehat\Delta=\Delta/b$。则 $f(bx)=H_0\widehat f(x)$，$E_*(bx)=bH_0\widehat E_*(x)$，从而
$$
                         R(bx)=b H_0^3\widehat R(x).
$$
原函数是否有理不变，且 $A\ne0$ 不变。因此可用 G1457 求出的五种 $\widehat H$，以下省略帽号。

## G1462b　逐项消除

因 $\deg f\le7,\ \deg E_*\le8$，故 $\deg R\le22$，$R/H^4=O(x^{-6})$。有理原函数的有限极点只能在 $H$ 的单根处，极阶至多三。减去无穷处常数后为 $O(x^{-5})$，故有
$$
    \frac{R}{H^4}=\left(\frac{N}{H^3}\right)',\quad
          \deg N\le16,\qquad H N'-3H' N=R.                    \tag{1462}
$$
按 $i=16,\ldots,0$ 递减，从 $x^{i+6}$ 项求 $N_i$，主元为 $(i-21)H_7$，始终非零。剩下的 $0$ 至 $5$ 次六个系数必须全为零。这个余量向量记为 $L(A,B,\Delta^2)$。计算中 $H$ 固定，从 $R$ 到余量的运算是线性的。
