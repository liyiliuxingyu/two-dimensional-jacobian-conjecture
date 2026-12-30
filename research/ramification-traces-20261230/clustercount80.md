# 同一像点上有多少个参数

## G5057a　分开前三阶和高阶部分

记 $H=|\mathcal P|$，$R=\max_y r_y$，只对像上的点取最大值。每个像点定义
$$
     a_y=\sum_{\phi(t)=y}\min(3,k_t),\qquad
     b_y=\sum_{\phi(t)=y}(k_t-3)_+ ,
     \qquad M_y=r_y+a_y+b_y .
$$
总有 $0\le a_y\le3r_y$。只需考虑有非零贡献的有限多个点。若暂写 $r=r_y,\ a=a_y$，直接计算
$$
 \begin{aligned}
     (r+a)(r+a-1)
       &=r(r-1)+a(2r+a-1)\\
       &\le r(r-1)+a(5r-1)\\
       &\le 16r(r-1)+4a .
 \end{aligned}
$$
最后一步用 $5r-1=5(r-1)+4$。

## G5057b　加回剩余各阶

加回 $b_y$ 时，新增 $b_y(2(r_y+a_y)-1)+b_y^2$，至多为 $(8R-1)b_y+b_y^2$。置 $D=\sum_y b_y\le4q$，则 $\sum a_y=6q-D$，而 $\sum_y r_y(r_y-1)=2H$。故
$$
 \begin{aligned}
   \sum_y M_y(M_y-1)
        &\le32H+24q+(8R-5)D+D^2\\
        &\le32H+4q+32qR+16q^2 .
 \end{aligned}
$$
这里 $R\ge1$，所以上界随 $D$ 增加。未分别令两个互补部分都取最大值。
