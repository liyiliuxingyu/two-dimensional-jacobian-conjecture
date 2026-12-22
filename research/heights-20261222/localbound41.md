# 低重根的横向指数界

## G1442a　可变系数的第一次出现

在 G1441 的一条轴上缩写 $a=a_i$。一般点附近取横参数 $u$ 使 $X-c=u^{aK}$，固定相位使 $u^{aR}Y$ 的常数项为 $\alpha$。设到目标的横向指数为 $e_i$。外积 $dX\wedge dY$ 的阶为 $e_i-1$，故沿轴第一个可变系数的位置为 $a\delta+e_i$。与 (1352) 相同，可改用此系数及余项作局部参数 $w$，遂有
$$
   u^{aR}Y=A(u)+u^{a\delta+e_i} w,\qquad
    A(0)=\alpha,\quad\deg A<a\delta+e_i .
$$
将 $t=u^a,\ z=A(u)+u^{a\delta+e_i}w$ 代入 $t^{pW}P$。$w^{p\mu}$ 的系数恰有阶 $p\mu(a\delta+e_i)$，因为除掉该幂后在 $u=0$ 就是首面在 $\alpha$ 的第 $p\mu$ 个 Taylor 系数，非零。$P$ 在一般轴点正则，负幂系数不可能在一开集上消失而不恒零，故
$$
               \boxed{\qquad
         e_i\ge\left\lceil\frac{a_i(W-\mu\delta)}{\mu}
                   \right\rceil .\qquad}                     \tag{1442}
$$

## G1442b　不同轨道相加

轴的赋值和剩余确定 $c,K/R,\alpha^K$，故在 (1376a) 中可将第二项扩大为对全部低重非零轨道的
$$
        \sum_{\text{轨道}}\sum_{i\text{ 在该轨道}}
                 f_i\left\lceil a_i(W-\mu\delta)/\mu\right\rceil .
$$
即使不知 $f_i,a_i$，每个轨道也至少贡献 $\lceil W/\mu\rceil-\delta$。单根时 (1441) 只有一项，(1376) 已给准确值。这里的结论不能直接用于产生外端的高重轨道。
