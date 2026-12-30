# 奇数步时每条真轴都双有理

## G3860a　模数不能先约掉

设 $\delta=d_i$。将 (3857) 改写为
$$
          (1+aD)(1+aD^-)=1+a m_0\chi .
$$
由 (3859)，在模 $m_0\delta$ 下链上相邻两数 $1+aD$ 互逆，故每隔两步重复。初值为 $1+a$，终值为
$$
                 1+aL=2+m_0 e\equiv2\pmod{m_0\delta}.
$$
这里 $\delta\mid r\mid e$。若链长为奇数，便得
$$
                  2(1+a)\equiv1\pmod{m_0\delta}.
$$
左边减一恰为 $m_0$，所以 $\delta=1$。若只取模 $\delta$，就会留下 $\delta\mid m_0$ 而无法完成这一步。

## G3860b　适用的全部串

当 $a\ge2$，化简串从 $A_P$ 开始且以 $A_P$ 结束，中间两类交替，故每条真轴到其像都双有理。$a=1$ 时，若 $C_R E$ 对数为奇数也有此结论。若对数为偶数，$1+a=2$，首尾同余不能排除 $\delta>1$。

最后这种情形还有次数约束。写第 $j$ 个平移的次数为 $v_j$，于是 $D_j=(3v_j+1)D_{j-1}$。偶数位置 $D_j\equiv1\bmod 3\delta$，奇数位置 $2D_j\equiv-1\bmod 3\delta$。代入递推得
$$
          \delta\mid 2v_j+1\quad(j\text{ 奇}),\qquad
               \delta\mid v_j+1\quad(j\text{ 偶}).
$$
下一步检查轴参数本身还能给出哪些限制。
