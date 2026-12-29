# 对任意中间域保留底圈

## G3648a　量词与约定

取复平面 Keller 对，依 [G3568](../pencil-monodromy-20261229/nonabelian62.md) 化为目标次数比 $p:q$，$p>q>1$，互素。记目标域、源域为 $F,L_0$，任取
$$
          F\subsetneq M\subseteq L_0,\qquad [M:F]=n .
$$
在 $M$ 的 $n$ 个嵌入上取单值群 $G$。记相应标号集为 $\Omega$。本组不要求 $M$ 由一元换底构造，不调用 [G3631](../pencil-monodromy-20261229/rationaldescent62.md) 的有理铅笔结论，也不使用一组终式图的总次数等于几何次数。

沿 [G3569](../pencil-monodromy-20261229/meridians62.md) 取 $q\alpha-p\beta=1$，
$$
               a=U^q/V^p,\qquad b=V^\alpha/U^\beta .
$$
在宽闭环带上固定充分大 $|b|$。以非固有值集共同首值 $\gamma$ 为心取小闭盘 $D$，所有删点均在其内部。记盘内、盘外环路的像为 $K,H$，固定 $a$ 而让 $b$ 正向绕一圈为 $B$。取盘外接入路径。以 $Z,P$ 表示绕 $a=0,\infty$ 的正向经线，以 $\delta$ 表示正向盘边，令 $ZP\delta=1$。

## G3648b　共轭与交换

由 [G3585](../pencil-monodromy-20261229/basecircle62.md)，$G=\langle H,K,B\rangle$。盘外与大 $b$ 外域的直积上无删点，故 $B$ 与 $H$ 交换。盘内删点随 $b$ 走出辫，盘边可固定。带接入路的穿孔盘丛中纤维基本群像正规，故
$$
                          BKB^{-1}=K .
$$
所以 $B$ 保持 $\operatorname{Fix}(K)$。这并不推出任一 $k\in K$ 都保持 $B$ 的轨道分划。
