# 全部横截指数共有的算术余量

## G2520a　无穷部分和非负差

在无穷直线上，$D_A,D_B$ 的公共点为 $[x:y:0]=[\zeta:1:0]$，其中 $\zeta\ne1$ 是两次数的公共单位根。每点至少贡献一。结合 G2519，记
$$
        \Delta_0=ab-Nn\lambda .
$$
因 $(a-1)(b-1)=ab-Nn$，得到
$$
             \Delta_0\ge
                \gcd(\lambda,K)-1+\gcd(a,b)-1\ge0 .          \tag{2520}
$$
这里只用首式本原性与平面交数，尚未使用任何单连通曲线的分类。

## G2520b　常数项的进位

精确展开得
$$
 N\big(mij-1-n\lambda-n\big)
          =\Delta_0+mdij-di-Nj .
$$
若 $di\ge2$，则
$$
  mdij-di-Nj=j(m(di-1)-d)-di
       \ \ge\ (m-1)(di-1)-d-1\ \ge0 ,
$$
因为 $m\ge d+2$。若 $di=1$，则 $i=d=1,\ j=n$，末三项为 $-n-1>-N$。两种情形下左边都是严格大于 $-N$ 的 $N$ 倍数，所以
$$
                        mij-1-n\lambda\ge n .                 \tag{2520a}
$$
这一步保留了截距。单有 $\lambda\le ab/(Nn)$ 的渐近斜率估计，不能直接省去这一核对。
