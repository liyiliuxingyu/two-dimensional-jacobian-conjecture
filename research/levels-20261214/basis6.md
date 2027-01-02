# 用五个一元多项式代替三角形系数表

## A41　所有允许行的显式基

以下在特征零工作。以 $d=m,n$ 分别考虑 A39 中所有满足权界和 (39) 的多项式，暂不要求首行非零、轴上取值或雅可比。给 $t,Z$ 赋权 $n,-j$。定义常数
$$
         c=c_3,\qquad e=-\theta c_2,\qquad
         h=\theta^2 c_1+\theta c_2 c_3 .
$$
取四个多项式
$$
   L_1=Z+\theta t,\qquad L_2=Z(L_1+c),\qquad
   L_3=Z(L_2+e),\qquad w=Z(L_3+h).
$$
它们都能换回原平面。事实上 $L_1=X^3W-c_1X^2-c_2X-c$，故 $L_1+c$ 被 $X$ 整除。由 $Z=A/X$ 得 $L_2=A(X^2W-c_1X-c_2)$，故 $L_2+e$ 亦被 $X$ 整除，商在 $X=0$ 取值 $\theta c_1+c c_2$。因此 $L_3(0,W)=-h$，给最后一步整除。四项的权依次为
$$
              \lambda_1=n,\quad \lambda_2=m,\quad
              \lambda_3=j+1,\quad \lambda_4=1 .
$$
其最高总次齐次式依次为 $Z^{i-1}(Z+\theta t)$，其中 $1\le i\le4$。

**基。** 对上界 $d$，一组基为
$$
    w^a\quad(0\le a\le d),\qquad
    w^a L_i\quad(1\le i\le3,\ 0\le a\le d-\lambda_i).
$$
这些多项式都满足条件，最高总次数分别为 $4a,4a+i$，两两不同。为证张成，在任意非零解的最高行 $r$ 上，由 A40 行核公式，允许的行空间维数为
$$
       \max(0,1+r-b_r-\lceil r/4\rceil).
$$
写 $r=4a+i,\ 0\le i\le3$，则
$$
           b_r=\max(0,3a+\lceil(a+ni-d)/(n+j)\rceil).
$$
因 $d\le n<n+j$，当 $i=0$ 时维数为一恰在 $a\le d$。其余三种情形，要求 $a+ni-d\le(i-1)(n+j)$，即 $a\le d-\lambda_i$。并且 $a+ni-d>(i-2)(n+j)$，故即使非零维数也只有一。于是最高项可从基中唯一消去，归纳即证。两空间维数分别是 $3j+4,6j+5$，包括常数项。

## A42　四条一元方程及其逆构造

令 $r=1/Z$，此处 $r$ 不再指行号。$w,r$ 是有理坐标，因为
$$
         L_3=wr-h,\quad L_2=wr^2-hr-e,\quad
         \theta t=wr^3-hr^2-er-c-1/r .
$$
由基和轴上取值，$\theta Q$ 中 $L_1$ 的系数必为一。$\theta P$ 中 $L_2$ 的系数也为一。为见后者，先设该系数为 $\lambda$，则在 $(w,r)$ 中两多项式的最高 $r$ 项分别是 $\lambda w r^2,w r^3$。因 $J_{t,Z}(w,r)=-\theta Z$，需有
$$
 J_{w,r}(\theta P,\theta Q)=\theta t r
                   =wr^4-hr^3-er^2-cr-1 .
$$
比较 $r^4$ 项得 $\lambda=1$。故可写
$$
    \theta P=a+b r+w r^2,\qquad
    \theta Q=d+u r+v r^2+w r^3 ,
$$
其中 $a,b,d,u,v$ 是 $w$ 的一元多项式，此处小写 $d$ 改指常数行多项式。它们满足
$$
      \deg a=m,\quad\deg d=n,\quad
      \deg b,\deg v\le j+1,\quad \deg u\le2j+1 .
$$
还需
$$
   b(0)=v(0)=-h,\qquad u(0)=-e-hv'(0).
$$
这正来自 $L_2,L_3,L_1$ 的表达式。比较其余四项，得
$$
 \begin{aligned}
   3w b'-b+2v-2wv'&=-h,\\
   3w a'+2b'v+u-bv'-2wu'&=-e,\\
   2a'v+b'u-bu'-2wd'&=-c,\\
   a'u-bd'&=-1 .
 \end{aligned} \tag{42}
$$

**逆向。** 给出上述次数、常数条件与 (42) 的任何复多项式解。可任取 $\theta\ne0$ 再从 $c,e,h$ 反解三个常数。令
$$
      B=(b+h)/w,\qquad V=(v+h)/w,\qquad
      U=(u+e+hV)/w .
$$
由常数项条件三者均为多项式，次数分别至多 $j,j,2j$。于是
$$
 \begin{aligned}
 \theta P&=(a+hB+e)+B L_3+L_2,\\
 \theta Q&=(d+hU+eV+c)+U L_3+V L_2+L_1 .
 \end{aligned}
$$
因此可以在两张图上同时取多项式，最高次数来自 $a,d$，雅可比由 (42) 及 $r^4$ 项恢复。轴上取值允许平移两个目标常数。A39 随即给出真正反例。这里没有凭有理坐标下的雅可比单独推出全局性，逆向证明使用了完整基和常数项条件。

**递推的第一步。** 若下标表示 $w$ 的系数，则第一式给
$$
           b_1=0,\qquad v_i=\frac{3i-1}{2(i-1)}b_i\quad(i\ge2).
$$
第三式在零处又给 $h(2a'(0)-u'(0))=c$。所以 $h=0$ 时 $c=0$，末式迫使 $e a'(0)=1$。确定 $b,u,v_1$ 和常数后，第二、三式依次确定 $a',d'$，每次除以 $w$ 前须验常数项。最后一式仍须恒等成立，同时需查次数。这个系统还没有得到解或一般矛盾。
