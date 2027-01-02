# 用一个整元恢复第二张图

## G2475a　坐标环的等式

令 $B_0=\mathbb C[x,y,w]/(D)$，$A_0=\mathbb C[\mathcal S]$。曲面因有限映到仿射平面而仿射。$\lambda$ 在第二图为 $T^2 Z-\Phi(T)/T$，在整张曲面正则。由 (2474a)，
$$
                          A_0=B_0+B_0\lambda .                \tag{2475}
$$
为证明生成性，在三个开集上作逆。$w$ 可逆时取 $L=\lambda/w$，$V$ 可逆时取 $L=U/V$。这两处不会有 $T=0$ 的点，因为第二图上恒有 $V=TU$。

## G2475b　第三个开集

$d_y$ 可逆时无 $L=0$ 的点，取
$$
    T=(\lambda+E)/d_y,\qquad
    Z=U-\lambda\frac{h-\delta}{w}
              -\lambda^2\frac{E-\eta}{w^2}+\beta+\alpha T .   \tag{2475a}
$$
式中的两个商都是 $w$ 的多项式。验证时在交叠处用
$$
     U-\lambda(h-\delta)/w-\lambda^2(E-\eta)/w^2
                          =wL^3+\eta L^2+\delta L .
$$
这正是 $Z-\beta-\alpha T$。各逆式在稠密开集成立，因各环都在曲面的同一函数域内，遂给出局部环的相等。最后 $w,V,d_y$ 生成单位理想，因为 $V-d_y=h$ 且 $h(0)=\delta\ne0$。这证明 (2475)，并表明右边就是 $B_0$ 的正规化。
