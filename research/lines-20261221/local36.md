# 单临界根处的局部整除定理

## G980a　取参数平方

取任意两个形式幂级数 $A(s,v),B(s,v)$，设
$$
       A_s B_v-A_v B_s=s^{e-1}H(s,v),\qquad H(0,0)\ne0 ,
$$
其中 $e\ge1$ 是整数，$A_v(0,v)$ 在零点有单根。不要求 G905，也不规定曲线。由形式隐函数定理，$A_v=0$ 有唯一过原点的根 $v=a(s)$。把 $A-A(s,a(s))$ 除以 $(v-a(s))^2$ 得单位，取其平方根乘 $v-a(s)$，用作新坐标 $w$。于是
$$
         A=f(s)+w^2,\quad f=A(s,a(s)),\qquad
         f' B_w-2w B_s=s^{e-1}K(s,w)
$$
且 $K$ 仍是单位。由常数项得 $\lambda=\operatorname{ord}_s(f-f(0))$ 为 $[1,e]$ 内的整数，$\operatorname{ord}_s B_w(s,0)=e-\lambda$。

## G980b　不能跨过零阶

置 $b_j(s)=[w^{2j+1}]B$，$b_{-1}=0$。则
$$
       (2j+1)f'b_j-2 b_{j-1}'=s^{e-1}[w^{2j}]K .             \tag{980}
$$
若 $\operatorname{ord}_s b_{j-1}=e-j\lambda>0,\ j\ge1$，其导数首项阶为 $e-j\lambda-1<e-1$，故 $b_j$ 的阶恰为 $e-(j+1)\lambda$。从 $b_0$ 开始，指数不能从正数直接跳到负数，因为 $b_j$ 正则。由此
$$
      \boxed{\quad \lambda\mid e,\qquad
      \operatorname{ord}_w(B(0,w)-B(0,-w))=2e/\lambda-1 .\quad} \tag{980a}
$$
当 $\lambda=e$ 时首个奇次项是一次；其余情况该临界根必为共同根。在 (978) 中，此点贡献恰为 $e-\lambda$。
