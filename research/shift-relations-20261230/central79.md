# 中心矩的一步递推

## G4944a　分部积分

对 $J\subseteq I$ 定义 $m_J=\mathbb E\prod_{j\in J}Y_j,\ s_J=\sum_{j\in J}a_j,\ p_J=\prod_{j\in J}a_j$。空集矩为一。因 $Y_j'=a_j(Y_j+1)$，在无穷端指数衰减，零处 $Y_j(0)=-a_j$，分部积分给出
$$
            (1-s_J)m_J=(-1)^{|J|}p_J+
                                   \sum_{j\in J}a_j m_{J\setminus\{j\}} .
$$
特别一阶为零，二阶为 $m_{\{i,j\}}=a_i a_j v(a_i+a_j)$，其中 $v(s)=1/(1-s)$。

## G4944b　三阶与四阶

若 $T$ 是权为 $a,b,c$ 的三元集，则
$$
            m_T=p_T w(a,b,c),\qquad
            w(a,b,c)=\frac{v(a+b)+v(a+c)+v(b+c)-1}{1-a-b-c}.
$$
若 $Q$ 是四元集，记 $U=\sum_{T\subset Q,\ |T|=3} w_T$，其中 $w_T=m_T/p_T$。则
$$
                         m_Q=p_Q(1+U)/(1-s_Q).
$$
以上三阶矩严格为正。以下需要四阶矩减去二阶矩配对后的非负性和统一上界。参数和的限制在此起作用。
