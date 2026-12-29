# 双根的代价只等于低次项指数的一半

## G3461a　三项式在同一条轴上既有单根又有重根

由 G3460，方程可按支撑写作
$$
 H=a V^\alpha+b V^iT^j+c T^\beta
             +d U^\gamma+e U^l V^r T^s=0 .                   \tag{3461}
$$
五个系数非零。中间项位于开线段，$i/\alpha+j/\beta=1$。前三项加第四项均达到最大次数 $M$。第五项次数严格小于 $M$，且 $l>0$，否则 $U$ 的最小面将包含该点。于是
$$
 \alpha\deg V=\beta\deg T=\gamma\deg U=M,\qquad 0<l<\gamma .
$$
按 (3456) 的方向重标首尾后，前三项为 $V^\alpha f(S)$，$S$ 是 $V,T$ 的 Laurent 单项式。$v$ 是两段整格长度按最大公因数约分后的总份数，$v\mid\alpha,\ v\mid\beta$。事实上 $j/\beta=u/v$ 为既约分数，同时 $i/\alpha=(v-u)/v$，必要时把 $u$ 换成 $v-u$。

在 $U$ 的任何素因子处，$S$ 为单位，剩余值必为某个非零根 $\xi$。三项式在非零处的根重数最多二，由 $1,k,k^2$ 的三列 Vandermonde 行列式得出。若为单根，原 $W$ 指数在此棱上是常数加 $\sigma$ 倍的 $S$ 指数，$\sigma\ne0$，故 $J_*$ 为单位。

## G3461b　没有最低阶抵消

若为双根，因 $U$ 无重而 $V,T$ 为单位，后两项阶分别为 $\gamma,l$，严格不等，故 $2\nu(S-\xi)=l$。前三项在 $J_*$ 中的合并值为
$$
           V^\alpha\big(k_{\rm left} f(S)+\sigma S f'(S)\big).
$$
导数一项的阶恰为 $l/2$，其余项阶至少 $l$。故 $\nu(J_*)=l/2$。由 G3460b 知单根与双根两种情形都必须实际出现。于是
$$
   \alpha,\beta\ge v\ge3,\qquad \gamma\ge l+1\ge3,\qquad
          \deg J_*\le (l/2)\deg U\le (M-\deg U)/2 .           \tag{3461a}
$$
这里没有将先前的 $Z_i/J$ 断言为多项式。实际上在双根分量前三项各自除以导数都会有极点。
