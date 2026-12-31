# 混合中心的交数与缺数

## G5806a　临界像先施加限制

采用 [G5509](../separated-heights-20261231/ordinarycontact86.md) 的全部条件。记 $w=pq-p-q$，$p>q>1$ 互素。取 $d=b_j$，$A_*=(w+C_j)d^2=2\delta_\Gamma-1$，$\ell=n-1$，$I=rA_*-\ell$。由 [G5714](../outer-parity-20261231/monoidinclusion88.md)，$I>0$ 必在 $\langle p,q\rangle$，若小于 $p$ 则为 $q$ 的倍数。

若 $I=q$ 或 $p$，由 [G5684](../outer-parity-20261231/shortestfunction88.md) 或 [G5715](../outer-parity-20261231/secondprimitive88.md)，临界像的次数半群分别为 $\langle pd,q\rangle$ 或 $\langle p,qd\rangle$，两生成元互素。次数缺数总数是正规化余长，按次数过滤即可。互素两生成元 $u,v$ 的缺数个数为 $(u-1)(v-1)/2$，按 $0,v,\ldots,(u-1)v$ 模 $u$ 逐类相加。故
$$
              C_jd^2=(d-1)(I-wd).
$$
$d>1$ 时 $C_j>0$。因 $2w\ge q$，排除 $I=q$。$I=p$ 时必须 $p>wd$，只剩 $(p,q,d)=(3,2,2)$，且 $C_j=1/4$。

## G5806b　固定三次模型的更强界

若临界像为 G5793 的指定结点水平，则 $d=1$，$p=m,\ q=3$。普通像未必属于非固有值集。$I=0$ 时由 [G5511](../separated-heights-20261231/zerointersection86.md) 得 $r=1$。正交数由 G5793 至少为 $m$，取等必有 $r=1$ 及 $\ell=m-3$。故 $r>1$ 时
$$
                        n\le r(2m-3)-m .
$$
这里的两种等号表都只是必要条件。
