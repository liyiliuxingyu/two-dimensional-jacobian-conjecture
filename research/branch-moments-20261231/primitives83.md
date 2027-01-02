# 行关系等价于有理原函数

## G5274a　逐列判别留数

取 $D(W)=P(W)-P(1)$，引入系数 $a_{ki}$，其中 $1\le k\le m,\ 0\le i\le3$。令
$$
 \begin{aligned}
 A_0(W)&=\sum_k a_{k0}W^k,\qquad
 A_i(W)=\sum_k a_{ki}(i-1)!\, k W^{k-1}\quad(i\ge1),\\
 \Omega&=\left(A_0\frac{D'}D+\sum_{i=1}^3\frac{A_i}{D^i}\right)dW .
 \end{aligned}
$$
对任一首根，以局部小圆积分 $W^k D'/(D-\varepsilon)$ 计算相邻整簇的幂和。取第 $i$ 阶导数后出现 $i!W^kD'/D^{i+1}$。对 $i\ge1$ 分部积分得到 $(i-1)!kW^{k-1}/D^i$。因此 $a$ 给出 G5271 的行关系，当且仅当 $\Omega$ 在所有首根处的留数都为零。

## G5274b　检查零点、中心及无穷

在零处 $D'/D$ 至多有一阶极点，$W\mid A_0$，其余项也正则。没有别的有限极点。故部分分式积分说明上述行关系等价于存在有理函数 $F$ 使 $dF=\Omega$。

在单根处 $F$ 极阶至多二，在中心一处至多十四，在无穷增长至多 $W^m$。因此可写
$$
               F=B/(H^2(W-1)^4),\qquad \deg B\le8s+4+m .
$$
这里 $H$ 是 G5253 的多项式。加一个常数的自由度对应 $B$ 加上分母的倍数。
