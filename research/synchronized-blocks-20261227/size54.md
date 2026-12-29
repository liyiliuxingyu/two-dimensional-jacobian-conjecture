# 实际多次分裂的最小次数

## G2593a　沿整条路径的加权间隔

沿一条末线依次取真分裂点 $1,\ldots,h$，设 $h\ge2$。用
$$
              u_i=d_i/\delta,\quad H_i=\phi_i/\delta,
                      \quad u_i=D_i H_i .
$$
各 $u_i$ 都是 $J=jf$ 的正倍数，严格递增。记 $w=w_1\ge2$。由 G2298 及 G2592，
$$
         H_i-H_{i+1}=w_i(u_{i+1}-u_i),\qquad
                     D_1\ge wJ,\qquad H_1\ge1+wJ .
$$
因此
$$
        \boxed{\quad n=H_1(1+tD_1)\ge
             (1+wJ)(1+twJ)\ge27,\qquad E\ge8 .\quad}          \tag{2593}
$$
末项因为 $E=u_h+H_h\ge u_1+J+1\ge wJ(1+wJ)+J+1$。

## G2593b　归一化的动点比例

从一条末线的行和可得
$$
      H_1=E-u_1+\sum_{s\ne r}
                       \left(\frac{\Delta(r,s)}{\delta}-u_1\right)
               \ge E-u_1+(w-1)J .
$$
第一层后仍同向的 $w-1$ 条末线至少再经历一个间隔。而 $u_1\ge2H_1$，故 $u_1\ge2(E+1)/3$。由 $n=H_1+t u_1\ge E+(t-1)u_1+1$ 得
$$
                 n\ge\frac{2t+1}{3}(E+1)\ge3(E+1).
$$
这一加强依赖实际单轴图的旋转作用，不能仅从穿孔盘的一组生成置换推出。
