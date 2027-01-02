# 只余两个整数都为一

## G3255a　利用零点的最小正次数

沿用 G3254b。若 $e d\ge p+h$，则由 (3254) 有
$$
               2H+e\tau\ge q_f+e d\ge p+q ,
$$
矛盾。故 $e=1$，且 $h>0$。用 $x=(k+1)\tau=kd+(v-b)q$ 及 $vq=s d$ 得
$$
       (k+1)h=\left(b-v+\frac{v}{s}\right)q .               \tag{3255}
$$
若 $t\ge2$ 且 $h\le d/2$，则 $d\ge p+h$，仍矛盾。若 $t\ge2$ 且 $h>d/2$，则 $H\ge h$，用 $H\ge q_f+(b-v)q_f$ 和
$$
                \tau+(b-v)q_f=vq_0
$$
得 $2H+\tau\ge h+q_f+v q_0\ge p+q$。故 $t=1$。

## G3255b　用整阶补足最后的差额

现在 $d=p$，$b\ge k$，后者由 $q_0>0$ 及 $b/k$ 为整数得到。只需证明 $2H\ge q+h$，因为这将与 (3253b) 矛盾。

若 $b>v$，令 $c=b-v\ge1$，则
$$
        \frac{q_0}{q}=\frac{k(c+v/s)}{b(k+1)},\qquad
            c\big(b+kv(1-1/s)\big)\ge k(c+v/s) .
$$
后式分别用 $b\ge k$ 与 $c(s-1)\ge1$。这给 $c q_f\ge q_0$，所以 $H\ge q$，而 $H\ge h$ 已知。

若 $b\le v$，由 (3255)，$h/q\le b/(s(k+1))$，$q_0/q\le k/(s(k+1))<1/2$。当 $b>s$ 时，$Q_f$ 上的非零根重数至多 $s$，(3251) 的接触阶至少二，故 $H\ge2q_f>q$。当 $b\le s$ 时，$2k+b\le s(k+1)$，从而 $2q_0+h\le q$，即 $2H\ge2q_f\ge q+h$。所有分支均已排除。
