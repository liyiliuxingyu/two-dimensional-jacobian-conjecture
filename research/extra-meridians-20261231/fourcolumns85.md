# 四次高度的参数比较

## G5425a　先用两个共同系数

$m=4$ 时由 $Q$ 的三次项得 $d=3b$，记 $r=[x^2]P=a+c$，即 $c=r-a$。两组参数以 $a_\pm=s\pm h,\ b_\pm=v\pm k$ 表示，$r$ 相同。令 $\Delta$ 表示一个系数在正负两组间的差除以二。由 G5424，
$$
 \begin{aligned}
 \Delta [x]P&=4h v-2k(r-2s),\\
 \Delta [x^2]Q&=2(-2h^3+3hrs-6hs^2-6kv).
 \end{aligned}
$$
若 $h=0$，则 $k\ne0$，否则数据相同。第二式给 $v=0$。此时 $a,c$ 相同而 $b,d$ 同时变号，$Q$ 常数项不变，矛盾。

## G5425b　代回另外两项

设 $h\ne0,\ t=k/h$，则
$$
          v=t(r/2-s),\qquad h^2=\tfrac32(r-2s)(s-t^2).
$$
由上式直接展开余下应相等的两项，
$$
 \begin{aligned}
   \Delta [1]P/h&=-(r-2s)(s-t^2)(r-4s-6t^2),\\
   \Delta [x]Q/h&=6t(r-2s)(s-t^2)(r-8s-2t^2).
 \end{aligned}
$$
两公共因子均非零。若 $t\ne0$ 则 $4s+6t^2=8s+2t^2$，即 $s=t^2$，矛盾。所以 $t=v=k=0,\ r=4s\ne0,\ h^2=3s^2$。
