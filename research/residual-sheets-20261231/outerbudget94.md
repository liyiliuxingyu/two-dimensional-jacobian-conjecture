# 一个层的整数差乘整层平方和

## G6136a　同层用单标号投影

在同一层 $j$ 上，写 $d_i=b_j a_i$。把 G6134a 代入 G6135 的第一式，乘以 $M s$，得到
$$
           M s\operatorname{diag}(1/B_i)
                          \succeq(F-M C_j)(d_i d_l)_{il}.
$$
事实上右边系数是
$$
       (M-s)(p+q-C_j)-s(w+C_j)=(p+q)M-pq s-M C_j .
$$
取各行系数 $B_i d_i$，给出
$$
                 \boxed{\quad (F-M C_j)
                    \sum_{i\in j} B_i d_i^2\le M s .\quad}
$$
$F-M C_j$ 非正时这一标量上界自动成立，不能借它限制该层次数。G6135 的跨层式依旧成立。

## G6136b　正幂指数全是整数的层

若 $b_j=1$，则 $C_j=0$。因此
$$
      q\sum_{i\in j}B_i a_i^2\le M s
                   \le M((p+q)M-q)/(pq) .
$$
若固定一条指数二的所选行，且 $t=a$，则 $B=a+1$，于是
$$
                        M^2>\frac{p q^2}{p+q}(a+1)a^2 .
$$
右侧在 $a$ 上为三次。这个强化来自共同首相位上一定存在的固定片，哪怕 $K$ 在自己的活动片上并不传递，也可使用。
