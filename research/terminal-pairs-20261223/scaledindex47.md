# 提取下标与边数的公共因子

## G1856a　将整个检验重新缩放

采用 G1850 的无限参数假设和 $m\nmid D$。取
$$
     a_0=\gcd(\nu,g),\quad \nu=a_0 b_0,\quad
        g=a_0 d_0,\quad \gcd(b_0,d_0)=1 .
$$
因为 $\nu\mid gh$，$b_0\mid h$。置
$$
                  X=g/\nu=d_0/b_0,\qquad T_0=s/g.
$$
由 $2\nu\le R=m-g,\ m\le2s<2g$ 得
$$
                X>2,\qquad 1/2+1/X\le T_0<1 .                \tag{1856}
$$
本章的 $X$ 是正有理数。若 $P$ 是素数，先只要求
$$
         P>h,\quad P\nmid d_0,\qquad
         P b_0=v d_0+n_0<h d_0,\quad
         1\le n_0\le s/a_0,\quad Q\nmid v .                  \tag{1856a}
$$
$Q$ 仍为 $(a/b)^g$ 的阶的一个素因子。允许 $P\mid a_0$，此时不能直接使用 G1822。

## G1856b　所有参与的幂和先除以相同的素数幂

对任意整数 $u$，令 $j=a_0(n_0-d_0u)$。因为 $n_0\equiv Pb_0\pmod {d_0}$，有 $\gcd(n_0,d_0)=1$，所以
$$
                  \gcd(j,D)=a_0 b',\qquad b'\mid h .
$$
令 $t=v_P(a_0)$，则对每个 $1\le i\le t$，$a_0 b'/P^i<a_0\le\nu$，因为 $P>h$。将 G1855b 中的 $d$ 取为 $a_0 b'$，在原本原根的 $j$ 次幂处代入，得
$$
                        S_j\in P^t\mathbb Z[\mu_{d_0h}] .
                                                               \tag{1856b}
$$
即使 $j$ 负，此处仍只用 $\xi^j$ 的阶。
