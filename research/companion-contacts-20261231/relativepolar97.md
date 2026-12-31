# 在两层曲面之间比较同一条一般原线

## G6409a　同一横坐标给两套系数

取
$$
        K\subseteq F'\subseteq F\subseteq L,\qquad
                     F\cap\mathbb C(x)=\mathbb C,\qquad n=[F:F'] .
$$
则 $F'$ 也满足 G6377，故有两张曲面 $T,T'$，两套极化 $\mathscr A,\mathscr A'$，两项公共分母纵次数 $r,r'$。字母上的撇号代表较低的层。取一张光滑射影曲面 $X$ 消去自然有理映射的不定点，
$$
        T\xleftarrow{\,p\,}X\xrightarrow{\,q\,} T',
          \qquad P=p^*\mathscr A,\qquad Q'=q^*\mathscr A' .
$$
$p$ 双有理，$q$ 泛有限，次数 $n$。由投影公式 $P^2=r,\ (Q')^2=n r'$。两者都数值有效。

## G6409b　混合交数没有额外的次数

由 G6385，取 $c$ 一般，使两个截面 $\mathcal H_c,\mathcal H'_c$ 都由同一原线 $x=c$ 双有理支配，还让上层截面避开 $p$ 的全部例外像点。后一点可行，因为每个固定点的非零齐次式只有有限个根。故拉回的 $p^*\mathcal H_c$ 就是严格变换。

$q$ 将它双有理地送到 $\mathcal H'_c$，因为两边的正规化参数均为 $y$，在原线上由相同的域包含诱导。于是
$$
                         P\cdot Q'=r'.
$$
这里的 $P$ 是可逆层类，与此前的首面多项式无关。
