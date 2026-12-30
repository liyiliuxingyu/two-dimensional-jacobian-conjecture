# 由四阶矩减去二阶配对

## G4945a　三元集的界

若 $s=a+b+c$，则
$$
                   2\le w(a,b,c)\le\frac{2}{(1-s)^2}\le 8 .
$$
下界由 $v\ge1$ 得到。上界用 $(1-s)(v(t)-1)\le t$，其中 $t$ 是任一两权之和。三次相加用 $\sum t=2s$，即得 $(1-s)^2 w\le2$。

对四元集 $Q$ 令 $s=s_Q$。则 $8\le U$ 且 $(1-s)^2 U\le8$。记
$$
         H_Q=m_Q-3\sum_{Q=J\sqcup K,\ |J|=|K|=2} m_J m_K ,
$$
其中只取三种无序配对。对每个配对写 $t=s_J,\ u=s_K$。由 $t+u=s$，有
$$
    0\le 1-(1-s)v(t)v(u)=\frac{tu}{1-s+tu}
               \le \frac{s^2}{(2-s)^2}\le\frac{4s^2}{9}.
$$

## G4945b　保留一个权和因子

置 $H=H_Q/p_Q$。由 G4944，
$$
                 U-8\le (1-s)H\le U-8+4s^2 .
$$
因 $U-8\le(2s-s^2)U,\ 4s^2\le s U/4$，且 $2s-s^2+s/4\le(7/2)s(1-s)$，得到
$$
              0\le H_Q\le\frac72\,s_Q
                        \sum_{i\in Q} a_i m_{Q\setminus\{i\}} .
$$
此处 $p_Qw_{Q\setminus\{i\}}=a_i m_{Q\setminus\{i\}}$。外面的 $s_Q$ 在后面按三元集收集时仍须保留。
