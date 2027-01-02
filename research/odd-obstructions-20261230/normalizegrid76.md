# 把次数放进步长

## G4743a　尺度

下面先设 $q\ge107$。令
$$
       e=1/q,\quad d=D/q,\quad t=1/T,\qquad
               e=\frac{t^2}{3-t^2},\quad |t|\le1/6 .
$$
取
$$
  A=q\delta,\quad B=q^2\eta,\quad C=q^3G_3,\quad
       M=q\mu_*,\quad \beta=b/q=\frac{6t-3t^2}{3-t^2}.
$$
此处 $e$ 记步长。$R_k=1+\beta/(4+e-ek-\beta)$。对 $0\le k\le N+3$ 有 $4+e-ek\ge2-3e$，且 $|\beta|<1/2$。因此所需的递推分母都不为零。

## G4743b　四个离散量

令
$$
 \begin{gathered}
     g_j=G_{j+3}/G_3,\quad X_j=H_{j+2}/(q G_3)\quad(j\ge0),\\
     k_j=(g_j-g_{j-1})/e,\qquad
     V_j=(X_j-X_{j-1})/e\quad(j\ge1).
 \end{gathered}
$$
$G_3\ne0$ 将在初值计算中核对。现在 $g_0=1$，只需再算 $K=k_1=q(G_4/G_3-1),\ X=X_0,\ V=V_1=(H_3-H_2)/G_3$。由 $g_1=1+eK,\ X_1=X+eV$ 起步。
