# 重分量上的线丛没有非平凡挠元

## G7181a　先看约化森林

设 $D$ 为 G7180 的除子。若 $D_{\rm red}$ 上线丛的某正次张量幂平凡，则在各分量上次数均为零，每个分量为射影直线，故线丛分别平凡。在每棵树选根，给出根上平凡化。再逐个调整子分量的非零常数，使与父分量在交点的平凡化相合。没有回路，不会出现额外条件。普通横截节点的函数就是两支上在节点取值相同的函数，故这些平凡化能粘合。

## G7181b　幂零理想的对数

写 $\mathcal I$ 为 $D_{\rm red}$ 在 $D$ 中的幂零理想。有单位层正合列
$$
  1\longrightarrow 1+\mathcal I\longrightarrow\mathcal O_D^*
             \longrightarrow\mathcal O_{D_{\rm red}}^*\longrightarrow 1 .
$$
每个约化连通分支上的整体单位都是常数，可在对应的增厚上取相同常数，故整体单位映射满。由上同调长正合列，
$$
  \ker(\operatorname{Pic}(D)\to\operatorname{Pic}(D_{\rm red}))
       \simeq H^1(D,1+\mathcal I)\simeq H^1(D,\mathcal I).
$$
第二个同构由特征零下截断对数及指数给出，右边是复向量空间，无非零挠元。由此整个 $\operatorname{Pic}(D)$ 无非平凡挠元。可与 [Stacks Project 的增厚线丛正合列](https://stacks.math.columbia.edu/tag/0C6Q) 对照。G7180 的 $\mathcal O_D(D)$ 因而平凡。
