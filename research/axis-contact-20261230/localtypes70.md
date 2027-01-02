# 末端图的退化临界点有哪些

## G4225a　第一坐标非零

先在 [G4192](../mixed-cubic-20261230/finalchart69.md) 的平面图上看 $V=WQ^2-\beta Q-C(W)$。在 $W=w_0\ne0$ 处选 $\sqrt W$ 的一个形式分支，令
$$
       X=\sqrt W\left(Q-\frac{\beta}{2W}\right),\qquad
                 G(W)=-C(W)-\frac{\beta^2}{4W}.
$$
有 $V=X^2+G(W)$。若此处临界，则 $X=0,\ G'(w_0)=0$。令 $s=\operatorname{ord}_{w_0}(G-G(w_0))\ge2$，可取局部参数 $Y$ 使
$$
                     V-V(w_0,Q_0)=X^2+Y^s.
$$
取根只需给乘在 $(W-w_0)^s$ 上的单位开根。梯度理想余长是 $s-1$。$s=2$ 已由 [G4197](../mixed-cubic-20261230/resonance69.md) 处理。

## G4225b　第一坐标为零

若 $W=0$ 处临界，必有 $\beta=0,\ Q_0^2=C'(0)$。当 $Q_0\ne0$ 时混合二阶导数非零而 $V_{QQ}=0$，为非退化临界点。否则设 $r=\operatorname{ord}_0(C-C(0))\ge2$。令 $Y^r=C(0)-C(W)$，$X=Q\sqrt{W/Y}$，得到
$$
                    V-V(0,0)=YX^2+Y^r .
$$
当 $r=2$ 时可配方成 $(Y+X^2/2)^2-X^4/4$，归入前一类。其余留到后文。平面图外的光滑临界点由 [G4194](../mixed-cubic-20261230/lengthproduct69.md) 给出，全部非退化。
