# 用有理函数次数排除整指数

## G773a　每个非终点都适用

回到 G747 的负阶分离，暂不限定 $B_t$。在任一非终点，有
$$
       L'-\eta(G'/G)L=1,\qquad
          \deg G=n,\quad\deg L=\ell=\eta n,\qquad \ell\ge2 .
$$
由 G735，$L$ 在 $G$ 的各根上都有单零。设这些根的重数分别为 $k_i$，$a$ 为不同根的数目，取
$$
            h=\operatorname{lcm}_i\operatorname{den}(\eta k_i).
$$
则
$$
        \boxed{\quad h>1,\qquad
              h\sum_{\eta k_i>1}(\eta k_i-1)\ge\ell-1 .\quad} \tag{773}
$$
考虑有理函数 $F=L^h/G^{h\eta}$。分母以各根的整数次幂解释，选择适当首常数即可。其导数是 $hL^{h-1}/G^{h\eta}$，所以在无穷点 $F$ 非零有限，且与极限的差恰有 $\ell-1$ 阶。在各有限点，只有 $\eta k_i>1$ 的根给极点，极阶为 $h(\eta k_i-1)$。局部次数不超过总次数得到不等式。若 $h=1$，每个 $\eta k_i$ 都是正整数，且不能等于一。左边为 $\ell-a\le\ell-2$，矛盾。

## G773b　唯一性

特别 $\eta$ 不是整数。上式中的 $h$ 也可能小于 $\operatorname{den}(\eta)$，不能先假设 $G$ 各重数互素。若 $L$ 有两解，差 $D\ne0$ 时有 $D'/D=\eta G'/G$。比较各根处的留数得到所有 $\eta k_i$ 都是整数，违反 (773)。所以有理解唯一。此结论排除了所有可能的多项式齐次解。
