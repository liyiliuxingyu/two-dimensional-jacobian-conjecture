# 三块恰好可加，四块出现一个共同差值

## G2052a　删去的集合也要在分组中

在 G2030 中令
$$
        D(E,F)=I(E,F)-\tau(E,F)
            =\big(L(E)+L(F)-L(E\cup F)\big)/2
$$
用于不交集合。若 $E,F,H$ 恰分割全部，则由对称性
$$
       D(E,F)+D(E,H)=L(E),\qquad
       \tau(E,F)+\tau(E,H)=\tau(E,F\cup H).
$$
即使单块有厚结构也成立。它没有承诺把一块分成更多小块后仍能逐项相加。

## G2052b　四块的同一个偏差

若 $E,F,H,K$ 恰分割全部，置
$$
 \begin{aligned}
       \eta&=\tau(E,F\cup H)-\tau(E,F)-\tau(E,H)\\
            &=D(E,F)+D(E,H)-D(E,F\cup H).
 \end{aligned}
$$
由 G2030 展开，得
$$
 \boxed{\quad 2\eta=\sum_{A\in\{E,F,H,K\}}L(A)
                 -L(E\cup F)-L(E\cup H)-L(E\cup K).\quad}     \tag{2052}
$$
三个减项对应把四块分成两对的三种方式，因此换任何排列，$\eta$ 都相同。特别
$$
          \tau(E,E^c)=\tau(E,F)+\tau(E,H)+\tau(E,K)+\eta .
$$
这里的 $E^c$ 取全部其余三块。G2049 的四单块给 $\eta=-4$。若有空块，直接由三块可加性得零。
