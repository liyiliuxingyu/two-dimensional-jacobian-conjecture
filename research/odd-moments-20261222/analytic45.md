# 平方首式的局部解析实现

## G1739a　存在性命题

设 $d\ge2,\ e\ge3$，$n$ 为 $d(e-1)+1$ 的正因子，且 $n>2d$。令
$$
      K=e-1,\qquad a=\frac{dK+1}{n},\quad
       \beta=2a-1,\qquad \Delta=n-2d>0 .
$$
则存在原点处的收敛幂级数 $U(s,x),V(s,x)$，使
$$
             J_{s,x}(U,V)=s^{e-1}.
$$
在赋权 $\operatorname{wt}(s,x)=(d,1)$ 下，第一目标首式为 $(s+x^d)^2$，第二目标首式为 $(s+x^d)^\beta$ 乘非零常数。两次临界值变化阶为 $2$ 与 $n/d$，对应重数 $d-1,d$。这一存在性命题允许 $\beta=1$。所用的 $n$ 恰为 G1723a 的整数。

## G1739b　先变动体积形式

在局部变量 $w,y$ 上固定
$$
       A=w^2+y^n,\qquad
       D=2w\partial_y-ny^{n-1}\partial_w .
$$
将寻找一元解析单位 $H(y)$，$H(0)=1$，以及解析函数 $B(w,y)$，满足
$$
                      D B=(w-y^d)^K H(y).                    \tag{1739}
$$
若已得到它们，取
$$
                s=w-y^d,\qquad x=\int_0^y H(z)\,dz .
$$
在零点可解析反演。因 $ds\wedge dx=H(y)\,dw\wedge dy$，把 $A,B$ 写成 $s,x$ 的函数就有要求的雅可比。这个换元仅是局部解析换元，不要求其逆是多项式。
