# 用加权平移缩短系数式

## G5898a　四个较短的多项式

共用 $p=4w/5,\ \lambda=(d+91w^4/125)/5$。对每个参数令
$$
         s=a-4w^2/25,\qquad z=(g+(aw+w^3)/5)/2 .
$$
这是可逆变换。用以下四个多项式，各权依次为 $6,7,9,10$，其中 $p,s,z,\lambda$ 权为 $1,2,3,4$。
$$
 \begin{aligned}
 T&=s^3-3\lambda s+3z^2,\\
 K&=z(s^2-\lambda)-pz^2,\\
 V&=-12zs(s^2-\lambda)-3p(s^4-2\lambda s^2)-8z^3,\\
 U&=s(s^2-5\lambda)^2+\tfrac{5p^2}{16}(2\lambda s^2-s^4)
        +10z^2(s^2-3\lambda)\\
  &\quad-\tfrac54 ps(s^2-\lambda)z-\tfrac{15}2 pz^3 .
 \end{aligned}
$$

## G5898b　相同系数等价于相同四个值

对 G5897 的系数函数，记 $\bar f=f(s,z)-f(0,0)$。利用上面的反代及 G5897b 展开，
$$
 \begin{aligned}
 \bar t&=-5T,\qquad \bar k-p\bar t/4=5K,\\
 \bar v+109p^3\bar t/64-315p^2 K/16&=5V/4,\\
 \bar q+41p^4\bar t/256+145p^3 K/64&=U .
 \end{aligned}
$$
这些等式逐项可逆。具体展开见 [quintictri91.py](quintictri91.py)，其中也在三次代数中直接核对了 G5897b 的两个等式。
