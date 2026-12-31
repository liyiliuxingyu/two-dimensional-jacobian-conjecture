# 首项也会随反解变化

## G5644a　第二行的一个判据

取 $u=ga/v,\ k_*=l+ga$。若 $u$ 不是偶整数，置 $K=\sigma_{o+4g}$。若是偶整数，置
$$
     K=\sigma_{o+4g}
               -\sigma_{o+u}\,\sigma_{o-u+4g}/\sigma_o .
$$
以下假定 $K\ne0$。因 $o$ 奇，$\sigma_{o+4g}\ne0$。在 $P_{k_*}$ 迹中，先用 $T_0$，只取奇标号，再把 $Z$ 换为 $\Theta(Y,P)$，所得记作 $F(Y,P)$。则
$$
 F(Y,P)-F(Y,0)
     = k_* C K(\lambda Y)^o A(P)+P\,O(Y^{o-1}) .
$$

## G5644b　减号从何而来

G5643 给直接变化 $k_* C\sigma_{o+4g} A(P)$，位于 $Z^o$。比它高的奇标号只有可能的首项，须 $u$ 为偶整数。此时第 $l$ 行在 $Z^{o-u}$ 处的系数变化为 $l C\sigma_{o-u+4g} A(P)$，更高处无变化。将 G5642 的方程在 $P$ 和零处相减，除以首项关于相对变化的导数 $o\sigma_o(\lambda Y)^o$，首个可能的相对变化为
$$
      -v C(\sigma_{o-u+4g}/\sigma_o)\,A(P)(\lambda Y)^{-u}.
$$
乘回 $(o+u)\sigma_{o+u}(\lambda Y)^{o+u}$ 即得第二项。低标号的变化都更低。忽略此项会把有条件的判据误作无条件的排除。[mirrorcoeff87.py](mirrorcoeff87.py) 在分圆商环检验了 $K$ 为零和非零的选择，见[输出](mirrorcoeff.log)。这些集合都没有通过先前的偶标号筛选。
