# 素数模四为三时的简式

## G4600a　将奇数位全部计入

仍在同时例外中，设 $\pi\equiv3\bmod4$，故 $\pi\ge7$。由 $\sigma_{j+1}=\pi\sigma_j-1$，
$$
    (\pi-1)\sum_{j<i}\sigma_j=i+\sigma_i-\sigma .
$$
将 G4595 中的 $\delta_j$ 全部换成一只能放宽限制，得到
$$
  (\pi-3)i\le(\pi-1)\min(l,t+\sigma)+(\pi+1)\sigma_i-2\sigma .
$$
若是第一族，$\sigma_i=0$。若是第二族，由 G4598 的 $h_i$ 偶及 $g$ 奇，必有 $h_i=g+1$，故 $(\pi+1)\sigma_i=2$。

## G4600b　只需两个整除阶的界

因此可取
$$
  i\le\left\lfloor
       \frac{(\pi-1)\min(l,t)+2}{\pi-3}
               +\frac{\pi+1}{\pi(\pi-1)}\right\rfloor .
$$
若 $l\le t$，上段原式给更强的严格不等式 $(\pi-3)i<(\pi-1)l+2$。

特别当 $\min(l,t)=1,\ \pi\ge11$，因为 $(\pi-1)+2+(\pi-3)(\pi+1)/(\pi(\pi-1))<2(\pi-3)$，得 $i\le1$。当 $\pi=7,\ l=1$，严格不等式同样给 $i\le1$。$\pi=7,\ t=1<l$ 时当前简式给 $i\le2$，需另验第二位。
