# 从盘外轨道取得两个整数

## G6131a　一般矩形层

恢复一般复矩形假想反例，目标为 $U,V$，约简次数 $p>q>1$ 互素。取 [G5488](../separated-heights-20261231/selection86.md) 的任一非平凡中间层，次数为 $M$。取整数 $q\alpha-p\beta=1$，在目标环面中置
$$
       A_0=U^q/V^p,\quad B_0=V^\alpha/U^\beta,\qquad
        U=A_0^\alpha B_0^p,\quad V=A_0^\beta B_0^q .
$$
这里 $A_0,B_0$ 只表示两个底坐标。$B_0$ 固定且模足够大时，在 $A_0$ 的共同首值 $\gamma\ne0$ 附近取小闭盘。设盘群为 $K$，令 $s$ 为其中至少被一个置换移动的片数。取全部原非固有值作穿孔或填回在下层非分歧者，所得群相同。

## G6131b　扣去一个严格正数

采用 [G3648](../intermediate-orbits-20261229/outside63.md) 至 [G3656](../intermediate-orbits-20261229/summation63.md)。在盘外群的每个轨道 $O$ 上，底圈轨道长 $r_O$，另有 $m_O\ge1$ 及 $h_O\mid p$ 或 $h_O\mid q$。新标号数为 $pqm_O/h_O$，其中恰 $((p+q)m_O-1)/h_O$ 个被盘边移动，余者对应的实际片被整个 $K$ 固定。因此
$$
    F=(p+q)M-pq s=pq\sum_O r_O/h_O\ge q,\qquad
                        2\le s<M .
$$
每个正项至少 $q$。$s\ge2$ 用 [G3569](../pencil-monodromy-20261229/meridians62.md) 的正规生成。记 $w=pq-p-q$，于是还有 $pq(M-s)=w M+F$。这里没有把若干盘边的移动数在全局标号上直接相加。
