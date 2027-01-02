# 两端的加权平均

## G3948a　任取两列

取 (3947) 的两个非零列 $l_0<l_1$，间距 $B=l_1-l_0$。对左列的下界只留 $(v-d_i)(p_i-l_0)_+$，对右列只留 $d_i(l_1-p_i)_+$。以 $\alpha,1-\alpha$ 加权，其中 $0\le\alpha\le1$。对每个 $i$，两个正部之和至少为 $B$，故
$$
    D_0\ \ge\ B\sum_i
            \min\{\alpha(v-d_i),(1-\alpha)d_i\}.
$$
此步没有假设 $p_i$ 已在两端之间，也不要求左右列都达到最大权。

## G3948b　直接确定最好的权重

写 $h=\lfloor\theta\rfloor$。因为
$$
  \min\{\alpha(v-d_i),(1-\alpha)d_i\}
                =(1-\alpha)d_i-(d_i-\alpha v)_+ ,
$$
这些最小值之和不超过
$$
      (1-\alpha)w-\sum_{i\le h}(d_i-\alpha v)
                      -(\theta-h)(d_{h+1}-\alpha v)=L_* .
$$
取 $\alpha=d_{h+1}/v$ 即同时达到等号。这个计算也包括整数 $\theta$。因而
$$
                   D_0\ge(l_1-l_0)L_* .                     \tag{3948}
$$
取 $\alpha=1/2$ 还有 $2L_*\ge\sum_i\min(d_i,v-d_i)$。这给出不必排序的较弱版本。
