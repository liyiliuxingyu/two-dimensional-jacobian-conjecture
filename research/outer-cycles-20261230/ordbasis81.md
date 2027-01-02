# 从普通支相遇处计算整个像环

## G5104a　单个剩余根的整基

固定 $0\le i<s,\ 0\le b<p$，仅取 $i-sb\equiv0\bmod j$。在 G5103 的每个普通根上用 $z^iv^b$ 作一般基。它们来自先按 $z^s=C_\alpha v^n$ 再按 $v^p=\alpha t$ 的自由基。正规化的对应基为
$$
         t^{-d_{ib}}z^iv^b,\qquad
        d_{ib}=\left\lfloor\frac{ni+sb}{ps}\right\rfloor .
$$
确实每个正规化支上的该单项式按底参数计算的阶均为 $(ni+sb)/(ps)$。也没有不同坐标组合后变为整元的遗漏。先用 $z$ 的 $s$ 次单位根作用投影到每个 $i$，它保持整个正规化。固定 $i$ 后不同 $b$ 的阶模一互异，最低阶不能抵消。最后取 $j$ 阶群不变部分即得上述基。

## G5104b　多个根不能各自自由取值

把 $z^{i+sL}v^B,\ L,B\ge0$ 投影到这些基上。它只占一组 $i,b$，$b\equiv B-L\bmod p$。给定 $i,b,L$，写
$$
  u=\lfloor(b+L)/p\rfloor,\qquad B=b+L-pu+pr,\quad r\ge0.
$$
以未除 $t^{d_{ib}}$ 的基为准，各普通根上的取值向量为
$$
            t^{2L-u+r}\big(\alpha^{r-u}(1-\alpha^2)^L\big)_\alpha .
$$
所有这些向量在 $O$ 上张成普通像格。因为各组分别已有满秩子格，有限模的完备性允许用多项式单项式计算整个形式像。
