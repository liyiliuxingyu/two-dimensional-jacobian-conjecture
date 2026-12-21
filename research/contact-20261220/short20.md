# 四重组分裂时的七阶与八阶矛盾

## G329a　沿第一支取两次偏导

独立复核 [G304](../square-20261219/split19.md) 的排除。保留 G303a–b 的二次关系、G304a 的两个末组极阶及其 (304a) 插值界。下面的证明不经过 G304b 的临界曲线或 G304c 的第二次降权，也不用末端自由变量趋零。

沿 $L\to\infty$ 的第一支 $Z=Z_1\sim-a_1 L^4$，把 $L,W$ 当作自变量，在 $\mathbb C(W)((L^{-1}))$ 内运算。由
$$
       Z^2+\phi(L)Z+\psi(L)=L^6 W,\qquad
       \phi\sim a_1 L^4,\qquad \deg\psi\le5,\qquad a_1\ne0
$$
可在 $Z/L^4=-a_1$ 的单根处唯一反演。故有
$$
 \begin{aligned}
        Z_W&=L^6/(2Z+\phi)=O(L^2),\qquad Z_L=O(L^3),\\
        J_{L,W}(U,V)&=c_* Z^3/(2Z+\phi)\sim c_* a_1^2 L^8 .
 \end{aligned}                                                \tag{329}
$$
这里 $O(L^h)$ 表示 Laurent 首次幂至多为 $h$。最后一式由 (303a) 乘 $Z_W$，不允许把旧坐标的 $Z$ 固定后仍对 $W$ 求导。

写 $U=A+ZB,\ V=C+ZD$。除 $p=4,q=3$ 外，(304a) 给 $D=0,\ \deg_L C\le1,\ \deg_L B\le3,\ \deg_L A\le5$。于是 $U=O(L^7),\ V=O(L)$。对 $L$ 求导至少降一，对 $W$ 求导不升阶，故行列式至多七阶，矛盾。

## G329b　例外参数只需降权一次

现在 $p=4,q=3$，次数界为
$$
     \deg_L A\le4,\qquad\deg_L B\le2,\qquad
     \deg_L C\le2,\qquad\deg_L D\le0 .
$$
按 G303 分权 $\operatorname{wt}(L,Z,W)=(1,4,2)$，对应 $\operatorname{wt}(T,z)=(-1,3)$。记 $W_*=T^4 z^2+a_1 Tz$。最高项在形式变量中已经是 $\alpha W^4,\beta W^3$，$\alpha\beta\ne0$，因为 $L^i W_*^j Z^k$ 在同权、$k=0,1$ 下由 $Z$ 的次数区分。因此 $D$ 为常数，$[L^2]B$ 也是常数。只剩 $[LW]B$ 可能使 $U_W$ 达到五阶。

直接取多项式
$$
             P=U^3-(\alpha^3/\beta^4)V^4 .
$$
首权二十四的两项在形式变量 $W$ 中已完全相消。若代回后 $P$ 有权二十三的项 $P_{23}$，由于
$$
             dP\wedge dV=3U^2 dU\wedge dV
$$
右边权为 $16+11=27$，而 $23+6=29$，知 $dP_{23}\wedge dW_*=0$。用权 Euler 导数收缩该式，得 $P_{23}^2/W_*^{23}$ 的微分为零。$W_*$ 含一次因子 $z$，指数二十三为奇数，故 $P_{23}=0$。

令帽号表示尚未代回 $W$ 时的同权部分。由于二十四权已先相消，二十三权只来自
$$
               3\alpha^2 W^8\widehat U_7
                 -4(\alpha^3/\beta) W^9\widehat V_5 .
$$
此式关于 $Z$ 至多一次，在 $W=W_*$ 后为零，所以由同一独立性在代入前也是零。$\widehat V_5$ 只可能含 $LW^2$，因 $C$ 的 $L$ 次数至多二且 $D$ 为常数。故 $\widehat U_7$ 不含 $LZW$，即 $[LW]B=0$。于是 $\deg_L B_W\le0$。

按 (329) 直接求导，
$$
 \begin{gathered}
 U_L=O(L^5),\qquad V_L=O(L^3),\\
 U_W=A_W+Z_WB+ZB_W=O(L^4),\qquad
 V_W=C_W+Z_W D=O(L^2).
 \end{gathered}
$$
故行列式极阶至多 $\max(5+2,4+3)=7$，又与八阶矛盾。这个论证允许 $[L^2]B$ 为非零常数，因而不依赖其是否能由下一层强制为零。

## G329c　审查边界

上述证明确认 G304 的条件结论。仍需 G303 的首式与正则分解以及 G304a 的末组投影和 (304a)。尤其不能把某一支上 $W$ 有界换成 $L,W$ 两变量独立而仍有相同上界，除非已经证明一般 $W$ 下的两支都落在相应末组。这里使用的正是 (304a) 在 $\mathbb C(W)$ 中的界。
