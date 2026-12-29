# 可以先消去哪一种共振

## G1803a　目标的整次平移

在 $1\le h\le \tau$ 中，$q\mid S-h$ 等价于 $q\mid p-h$。若 $c$ 是奇数，$p\equiv2d-\tau\pmod{2d}$，无此 $h$。若 $c$ 是偶数，唯一可能是 $h=t_*$。可同时在两端作一次目标变换
$$
                         V\longmapsto V+\lambda U^{(p-h)/q}.
$$
它将 $C_\pm$ 改变 $\lambda u^h A_\pm^{(p-h)/q}$，不改变较低层。在第 $h$ 层的 $\phi$ 上增加 $-q\lambda P^{(S-h)/q}/K$。在本章考察的前置条件下，两端 $\phi$ 的 $M_h$ 次系数相同，因为由 (1798) 及 (1798a) 之前的次数界，
$$
      \deg(\phi_+-\phi_-)\le kS-b+1 < M_h ,
                                                               \tag{1803}
$$
其中 $\deg\Delta P\le kq-b,\ \deg\Delta Q\le kp-b$，并用了 $b\ge Bd>k\tau+1$。所以一个 $\lambda$ 可在两端同时消去共振。若有更早的不可消共振，本论证只在该层为止。

## G1803b　后续次数估计仍可用

取 $t=(p-h)/q$。$u^h A_\pm^t$ 在第 $l$ 层的次数至多 $k(p-h)+\lfloor(l-h)/\tau\rfloor$，且幂次满足 (1798) 的第二目标同余，因为 $kh+\tau^{-1}h\equiv0\pmod d$。其差利用
$A_+^t-A_-^t=(A_+-A_-)\sum_{j=0}^{t-1}A_+^jA_-^{t-1-j}$，
得到次数至多 $k(p-h)-b+\lfloor(l-h-g)/\tau\rfloor$。两界足以继续使用 G1798 的上界。这里没有更改第一目标，故 (1798a) 的两项保持不变。
