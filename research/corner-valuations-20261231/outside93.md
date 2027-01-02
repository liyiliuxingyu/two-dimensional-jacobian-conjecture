# 剩下的标号会形成两点轨道

## G6099a　在同一张片上比较两条路径

若存在 $x\notin K\cup B\cup B'$，则
$$
                         Lx=qx=Tx,\qquad Tx\notin K .
$$
由 $E,A\subset K$，$x$ 不在 $E,A$，且也不在 $A'$，否则 $Tx\in A$。故 $L_1x=Lx=Tx=Qx$。但 $L_1$ 保持 $W$，所以 $x,Qx$ 对 $W$ 的隶属相同。$Q$ 交换 $W,QW$ 这两个不交集合，故 $x\notin H$。于是 $R_0 x=Qx=Tx$。

综上，三个对合都交换 $x,Tx$。$F$ 固定 $x$，又与 $T$ 交换，必也固定 $Tx$。这给不超过两点的非空不变集，违背 G6095 在 $2M>2$ 个标号上传递。故 $K^c\subset B\cup B'$。

## G6099b　另一路没有用到额外对称性

交换 $L,R_0$，同时交换 $L_1,R_1$、$Q,q$、$A,B$、$A',B'$ 与 $W,V$。G6096 至 G6098 的条件仍成立，故 $H^c\subset A\cup A'$。对称交换的是一组等式和条件，无须构造给定覆盖上的对合。

由 G6098，$|K^c|=|H^c|=|E|$。代入 $|K|=4s_-,\ |H|=4s_+$，得
$$
                       2M=4s_-+2s_3=4s_++2s_3 .
$$
[MiddleRoot.lean](MiddleRoot.lean) 核对图根包含、余片推理、两点不变集和整数结论共[五条定理](middlerootlean.log)。
