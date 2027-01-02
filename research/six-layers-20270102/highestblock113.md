# 将同一张行表译成 P 的指数

## G7704a　自动核对下降量

第 $i$ 层目标项为 $(-P)^R t^{11-i-R}$。按 [G7703](directtest113.md) 令两个 $t$ 指数相等，消去 $h,l,m,R$ 后得
$$
                  i=j+3v+4c+2a+3e .
$$
另一方面，若该位置在正向展开中对应 $\pi^h$，则 $4R=11-i+h$。$h>3(11-i)$ 恰等价于 $11-i-R<0$。这些索引等式由 [形式文件](ChartWeights.lean) 核验。

## G7704b　方阵与保留式的位置

用该转换把 [G7685](rowsets113.md) 的后两列译成如下 $P$ 指数。
$$
 \begin{array}{c|l|l}
 i & R_{\rm in} & R_{\rm out}\\ \hline
 1&\varnothing&\varnothing\\
 2&10&\varnothing\\
 3&9,10&\varnothing\\
 4&9,10&8\\
 5&7&8,9\\
 6&6&7,8,9
 \end{array}
$$
[逆向程序](direct113.py) 直接以这张表为输入，不调用先前的列恢复函数。雅可比行另按第一图的 $h l_G-l_F m$ 乘四生成。
