"""Worked examination solutions; verify numerical results before publication."""
from build_idat7215_content import C,OUT,worked
import json, math
import numpy as np
from scipy.signal import ss2tf

worked('P25-1','python','2025 Q1：语言比较、列表元组与五段代码','2025-5-15考卷.pdf · PDF p.2；PY01、PY04–PY07',r'''
**(a) 6分：高低阶语言与翻译。** 高阶用可读抽象表达算法，低阶接近处理器。分别举 C/Python 与汇编/机器码；解释 compiler、interpreter、assembler 的职责。完整中英模板见 Q-PY01。不能把C称为低阶以便硬凑“编译=低阶”。

**(b) 4分：list 与 tuple。** 两者有序、支持索引、可有重复；list可变，tuple元素引用不可直接修改。模板见 Q-PY04。

**(c) 15分：代码输出。** 已查看原题，扫描文本把数字5、8及切片负号误识别的地方已按图片核实。

| 小题 | 输出 | 推理 |
|---|---|---|
| i | `30` | tuple索引2是第3项 |
| ii | `[0 2 4 6 8 10 12 14 16 18]` | arange(10)含0至9，数组逐项乘2 |
| iii | `[1 5]` | 取矩阵(0,1)、(1,2)，不是子矩阵 |
| iv | `[25 20 18]` | axis=1每行求和，第一行5+6+8+6 |
| v | `[1, 6]` | 降序[9,8,7,6,3,1]后取索引5、3 |

数组输出通常没有逗号，Python列表输出有逗号；解释时关键是值、次序、形状正确。
''')
worked('P25-2','control','2025 Q2：确定/随机、极零点、PID、状态空间','2025-5-15考卷.pdf · PDF p.3；CT02、CT03、CT07–CT09',r'''
**(a) 5分：确定与随机系统。** 写同一输入和初始状态下是否产生相同轨迹；配图为重复轨迹重合与随机波动。中英模板 Q-CT02；插图见知识详解的确定/随机示意。

**(b) 6分：极零点。** 原图为 G(s)=(s+8)(s+14)/[s(s+4)(s+10)]。零点为−8、−14（画○），极点为0、−4、−10（画×），都在实轴。**不能把−8抄成−5**。

按课件极点图分类，有一个原点简单极点且其余在左半平面，称 **marginally stable 临界稳定**。需区分：不是渐近稳定，也不满足BIBO稳定。英文可写：The poles are 0, −4 and −10 and the zeros are −8 and −14. Following the slide’s pole-location terminology, the simple pole at the origin gives marginal stability; the system is not asymptotically or BIBO stable.

**(c) 4分：PID与设计。** 写比例、积分、微分及公式，按“观察开环→P改善上升时间→D减超调→I除稳态误差→协调调参”回答；不必三项用齐。中英模板 Q-CT07。

**(d) 10分：原图 m x″+B x′+kx=F(t)，输出位移x(t)。** 将图中物理阻尼B暂记b，避免和输入矩阵混淆。

1. 定义状态 z1=x，z2=x′，输入u=F，输出y=x。
2. z1′=z2；z2′=−(k/m)z1−(b/m)z2+(1/m)u。
3. A=[[0,1],[-k/m,-b/m]]，Bmat=[[0],[1/m]]，C=[1,0]，D=0。

**English model answer:** Choose z1=x and z2=dx/dt. Dividing the force-balance equation by m gives z2′=−(k/m)z1−(B/m)z2+F/m, with z1′=z2. Hence z′=Az+BmatF, y=Cz, where A=[[0,1],[-k/m,-B/m]], Bmat=[0,1/m]ᵀ, C=[1,0] and D=0. State explicitly that the output is displacement.
''')
worked('P25-3','ml','2025 Q3：三种学习、灯泡贝叶斯与层次聚类','2025-5-15考卷.pdf · PDF p.3；ML01、ML06、CL03',r'''
**(a) 9分：三种学习各写“输入反馈、学习目标、例子”。** 监督：带标签→预测类别/数值→缺陷分类；无监督：无目标标签→找结构→顾客聚类；强化：行动获得奖励→最大化累计回报→机器人导航。中英模板 Q-ML01。

**(b) 12分：灯泡缺陷率2%，题中测试正确95%。** 原文没有分别明确敏感度与特异度，不能把某个补充假设伪装成原题已给。

按常见命题意图，**先注明假设 P(+|D)=.95、P(−|非D)=.95**，则假阳性率=.05。

P(D且+)=.02×.95=.019；P(非D且+)=.98×.05=.049。

P(D|+)=.019/(.019+.049)=.2794118≈**27.94%**。

**English model answer:** Assuming the stated 95% correctness means both sensitivity and specificity are 95%, let D denote a defective bulb. Bayes’ theorem gives P(D|+)=(0.95×0.02)/[(0.95×0.02)+(0.05×0.98)]=0.2794, approximately 27.94%. If only an overall accuracy is provided, the posterior cannot be uniquely determined without further test characteristics.

字面上若“positive时correct的概率95%”已指阳性预测值，答案就直接是95%；因此复习时理解为何需要澄清，而不是无条件背27.94%。试场按老师明示的参数定义作答，若未明示就写出自己的假设和计算。

**(c) 4分：层次聚类。** 定义反复合并形成树状图；优点展示层次、可事后选K；缺点计算/内存成本、对距离敏感、合并难撤回。中英模板 Q-CL03。
''')
worked('P25-4','search','2025 Q4：A*、BFS/DFS、专家系统与分类聚类','2025-5-15考卷.pdf · PDF p.4；AI03、AI04、ES03、ML01',r'''
**(a) 6分：A* 与 UCS。** UCS用g，A*用g+h；解释h估计剩余代价、h=0退化UCS，以及最优性条件。模板 Q-AI04。

**(b) 8分：从S开始，按图中从左到右遍历。** 原图有多个同名D、G，下面用位置消歧，不是修改原题。

树结构：S的孩子为A、G右；A的孩子为B、C；B→D左→G左下；C的孩子为D中、G中右；D中→G中下。

**完整BFS层序**：S → A → G右 → B → C → D左 → D中 → G中右 → G左下 → G中下。

**完整DFS先序**：S → A → B → D左 → G左下 → C → D中 → G中下 → G中右 → G右。

若任务明确是“搜索到第一个目标G就停”，BFS为 S→A→G右，DFS为 S→A→B→D左→G左下。原题使用traverse，应优先给完整遍历，并注明左右顺序和同名节点是不同位置。

**English explanation:** BFS expands nodes level by level using a queue. DFS follows the left branch to its deepest node before backtracking. Repeated labels in this tree represent distinct node occurrences. The stopping rule must be stated: full traversal differs from stopping at the first goal.

**(c) 5分：浅层与深层专家系统。** 表层经验规则 vs 因果/结构模型；深层结合规则与模型推理，不是深度神经网络。模板 Q-ES03。

**(d) 6分：分类与聚类。** 分类用标签学习既定类别，如logistic regression、decision tree、naive Bayes、KNN；聚类无目标标签并发现分组，如K-means、hierarchical clustering。

**English model answer:** Classification is supervised learning that predicts predefined class labels from labelled training data, for example logistic regression, decision trees or naive Bayes. Clustering is unsupervised learning that groups observations by similarity without target labels, for example K-means or hierarchical clustering. Cluster numbers do not automatically identify real class names.
''')

x,y,w1,b1,w2,b2,eta=.5,.8,.4,.2,.6,.1,.1
def loss(v):
 w1,b1,w2,b2=v; a=1/(1+math.exp(-(w1*x+b1))); z=w2*a+b2
 return .5*(z-y)**2
a1=1/(1+math.exp(-(w1*x+b1))); z1=w1*x+b1; z2=w2*a1+b2
d2=z2-y; d1=d2*w2*a1*(1-a1)
v=np.array([w1,b1,w2,b2]);grad=np.array([d1*x,d1,d2*a1,d2]);new=v-eta*grad
for i in range(4):
 e=np.zeros(4);e[i]=1e-6
 assert abs((loss(v+e)-loss(v-e))/(2e-6)-grad[i])<1e-8
assert loss(new)<loss(v)
worked('P25-5','deep','2025 Q5：FCN/CNN比较与一次反向传播（18分）','2025-5-15考卷.pdf · PDF p.4；DL03、DL06',f'''
**(a) 7分：全连接与卷积。** 说明全连接、局部感受野、权重共享、空间结构和参数量；画密集连线与共享核滑动图。FCN在本卷是Fully Connected Network。中英模板 Q-DL06。

**(b) 18分：先完整抄出题设。** x=0.5，目标y=0.8，w1=0.4，b1=0.2，w2=0.6，b2=0.1，学习率η=0.1。隐藏层sigmoid，**输出层线性**，L=½(y−z2)²。

**第一步：前向。** z1=w1x+b1=0.4；a1=σ(0.4)={a1:.8f}；z2=w2a1+b2={z2:.8f}；L={loss(v):.8f}。

**第二步：输出层梯度。** δ2=∂L/∂z2=z2−y={d2:.8f}。

∂L/∂w2=δ2×a1={grad[2]:.8f}；∂L/∂b2=δ2={grad[3]:.8f}。

**第三步：隐藏层梯度。** σ′(z1)=a1(1−a1)={a1*(1-a1):.8f}。

δ1=δ2×w2×a1(1−a1)={d1:.8f}。

∂L/∂w1=δ1×x={grad[0]:.8f}；∂L/∂b1=δ1={grad[1]:.8f}。

**第四步：统一用旧参数更新。** w1new={new[0]:.8f}；b1new={new[1]:.8f}；w2new={new[2]:.8f}；b2new={new[3]:.8f}。

全部使用 θnew=θold−0.1×梯度。梯度为负时参数增大，不要把符号误写成再减去绝对值。更新后同样本损失约{loss(new):.8f}，小于更新前。

**English model answer:** Forward propagation gives z1=0.4, a1={a1:.6f} and z2={z2:.6f}. Since the output is linear and L=½(z2−y)², δ2=z2−y={d2:.6f}. Thus the output gradients are δ2a1 and δ2. Backpropagating gives δ1=δ2w2a1(1−a1)={d1:.6f}, and the hidden gradients are δ1x and δ1. Updating all parameters using their old values gives w1={new[0]:.6f}, b1={new[1]:.6f}, w2={new[2]:.6f}, b2={new[3]:.6f}.

本解答的四个梯度已用中心有限差分核验。不能把课件“sigmoid输出+BCE”的例题数值直接抄到此题。
''')

# Verify 2024 state/transfer consistency.
A=np.array([[0,1,0],[0,0,1],[-4,-3,-2.]])
B=np.array([[0],[0],[5.]])
num,den=ss2tf(A,B,[[1,0,0]],[[0]])
assert np.allclose(den,[1,2,3,4]) and np.allclose(num[0],[0,0,0,5])
roots=np.roots([2,4,6,8])
worked('P24-2','control','2024 Q2：三阶方程的状态空间、传递函数与积分控制','IDAT7215-2024-5考卷.pdf · PDF p.3；CT05–CT09',f'''
原图：**2y‴+4y″+6y′+8y=10u(t)**。先除以2，再定义状态，不能漏掉最高阶系数。

**(a) 8分：** x1=y，x2=y′，x3=y″；x1′=x2，x2′=x3，x3′=−4x1−3x2−2x3+5u。

A=[[0,1,0],[0,0,1],[-4,-3,-2]]；B=[0,0,5]ᵀ；C=[1,0,0]；D=0。

**English:** Let x1=y, x2=y′ and x3=y″. After dividing the original equation by 2, the last state equation is x3′=−4x1−3x2−2x3+5u. The other equations are x1′=x2 and x2′=x3, with output y=x1. These yield the matrices stated above.

**(b) 7分：** 零初始条件下，(2s³+4s²+6s+8)Y=10U。因此 G(s)=10/(2s³+4s²+6s+8)=5/(s³+2s²+3s+4)。

**(c) 6分：** 阶跃输入是有界输入，发散阶跃输出足以证明非BIBO稳定；但一个有界阶跃响应不足以证明对全部有界输入稳定。极点看系统模态，零点会改变响应形状，不能通过零点位置直接代替极点判稳定。该例极点约 −1.650629、−0.174685±1.546869i，实部都负。

**English:** A divergent step response proves failure of BIBO stability, but a bounded response to one step alone does not establish stability for every bounded input. Pole locations describe system modes; zeros affect the input–output response but do not replace the pole test. Here all poles have negative real parts.

**(d) 4分：** PID公式见CT07。增大Ki强化累积误差修正，通常有助于减少或消除对应稳态偏差；但可能增大超调和振荡、延长调节时间，过大还会失稳。不能只写“Ki越大越好”。

**English:** Increasing integral gain strengthens the response to accumulated error and can remove steady-state offset under suitable stable conditions. Excessive integral action may increase overshoot and oscillation, slow settling and destabilize the loop. The gains must be tuned together.
''')
worked('P24-3','search','2024 Q3(b)：Greedy 与 A* 的原图路线','IDAT7215-2024-5考卷.pdf · PDF p.3；AI04',r'''
原图中边上的数是实际费用，节点旁的数是h；目标J取h=0。从A到J按未访问候选节点选择。

**Greedy：** A后比较B(h8)、F(h6)，选F；F后G(h5)、H(h3)，选H；H后I(h1)，选I；再选J(h0)。路径 **A→F→H→I→J**，真实总代价 **3+7+2+3=15**。不能把h小当成边短。

**A*：** 从A生成B(g6,h8,f14)、F(g3,h6,f9)，取F；生成G(g4,h5,f9)、H(g10,h3,f13)，取G；生成I(g7,h1,f8)，取I；生成J(g10,h0,f10)，另有H可改进为g9/f12、E为g12/f15。下一步取J停止。

最短路径为 **A→F→G→I→J**，总代价 **3+1+3+3=10**。

| A*取出的节点 | g | h | f |
|---|---|---|---|
| A | 0 | 10 | 10 |
| F | 3 | 6 | 9 |
| G | 4 | 5 | 9 |
| I | 7 | 1 | 8 |
| J | 10 | 0 | 10 |

**English:** Greedy search ranks candidates only by h and follows A–F–H–I–J at cost 15. A* ranks the frontier by g+h and follows A–F–G–I–J at cost 10. The heuristic estimates remaining cost and must not be added to the final actual path cost. A better route to an already generated state should update its g and parent.
''')
worked('P24-4','ml','2024 Q4：交叉验证、朴素贝叶斯、疾病检测、IoT','IDAT7215-2024-5考卷.pdf · PDF p.4；ML02、ML06、ML07、EX01',r'''
**(a) 4分：** K折交叉验证每轮留一折验证、其余训练，做K次并汇总；调参不碰最终测试集。模板 Q-ML02。

**(b) 6分：** 写条件独立假设与先验×条件似然乘积，再比较Gaussian连续值、Multinomial计数、Bernoulli二元。模板 Q-ML07。

**(c) 10分：** 此题明确给出敏感度和特异度均95%，患病率1%，没有2025题的参数歧义。

P(D|+)=.95×.01/[.95×.01+.05×.99]=.0095/.059≈**16.10%**。

**English:** Let D be disease. Sensitivity is P(+|D)=0.95 and the false-positive rate is P(+|not D)=0.05. Then P(D|+)=(0.95×0.01)/[(0.95×0.01)+(0.05×0.99)]=0.1610, approximately 16.10%. The low prevalence makes false positives substantial relative to true positives.

**(d) 5分：** IoT定义及perception/network/application三层职责和例子，见Q-EX01。其详细本学期课件未找到，标为历史补充。
''')
pts=np.array([[1,1],[1.5,2],[3,4],[5,7],[3.5,5],[4.5,5],[3.5,4.5]])
centres=pts[[0,3]].copy();km=[]
for _ in range(2):
 dist=((pts[:,None,:]-centres[None,:,:])**2).sum(axis=2)
 labels=dist.argmin(axis=1)
 centres=np.array([pts[labels==i].mean(axis=0) for i in range(2)])
 km.append((labels.tolist(),centres.tolist()))
assert km[0][0]==[0,0,0,1,1,1,1]
assert km[1][0]==[0,0,1,1,1,1,1]
worked('P24-5','cluster','2024 Q5：K-means两轮、两种连接与混淆矩阵','IDAT7215-2024-5考卷.pdf · PDF p.5；CL02、CL03、ML04',r'''
**(a) 10分：** 点A1=(1,1)、A2=(1.5,2)、A3=(3,4)、A4=(5,7)、A5=(3.5,5)、A6=(4.5,5)、A7=(3.5,4.5)；初始中心A1、A4。

**并列约定：** 第一轮A3到两中心的平方距离都为13，本解将并列点分给编号较小的簇。若采用另一明确约定，中间结果会不同，不应把某个未说明的中间答案当唯一标准。

| 完成轮次 | C1成员 | C1新中心 | C2成员 | C2新中心 |
|---|---|---|---|---|
| 1 | A1,A2,A3 | (1.833333,2.333333) | A4,A5,A6,A7 | (4.125,5.375) |
| 2 | A1,A2 | (1.25,1.5) | A3,A4,A5,A6,A7 | (3.9,5.1) |

例如第二轮A3到第一簇中心的平方距离≈4.1389，到第二簇≈3.1563，因此转到C2。每轮先全部分配，再求均值。

**English:** Assign all points using the current centroids, then recompute the centroids as coordinate means. A3 is initially tied, so state a tie-breaking rule. With ties assigned to the first cluster, iteration 1 gives C1={A1,A2,A3}, μ1=(1.833333,2.333333), C2={A4,A5,A6,A7}, μ2=(4.125,5.375). Iteration 2 gives C1={A1,A2}, μ1=(1.25,1.5), C2={A3,A4,A5,A6,A7}, μ2=(3.9,5.1).

**(b) 10分：原距离表** AB1、AC2、AD2、AE3、BC2、BD5、BE4、CD3、CE6、DE6。

**Single-link：** AB在1合并；AB与C在2合并；ABC与D在2合并；ABCD与E在3合并。由于2并列，C、D的合并先后可交换，需注明规则；树状图合并高度为1、2、2、3。

**Complete-link：** AB在1合并；AB与C的距离max(2,2)=2，合并ABC；ABC到D为max(2,5,3)=5，到E为max(3,4,6)=6，因此ABC与D在5合并，最后E在6合并。高度为1、2、5、6。

**English:** Single linkage updates a merged cluster’s distances using minima, giving merge heights 1, 2, 2 and 3 under the stated tie rule. Complete linkage uses maxima, giving 1, 2, 5 and 6. A dendrogram must label the vertical merge heights, not merely draw group membership.

**(c) 5分：** 画清真实/预测轴，写Accuracy=(TP+TN)/N，Precision=TP/(TP+FP)，Recall=TP/(TP+FN)，F1=2TP/(2TP+FP+FN)，并各解释分母含义。中英模板Q-ML04。
''')
worked('P22-B','ml','2022 Q3(b)：另一组贝叶斯参数','IDAT7215-2022-12考卷.pdf · PDF p.4；ML06',r'''
已知基因缺陷率2%，有缺陷者阳性80%，无缺陷者也有10%阳性。这里给的是假阳性率10%，不是特异度10%。

P(D|+)=.8×.02/[.8×.02+.1×.98]=.016/.114≈**14.04%**。

**English:** The prior is P(D)=0.02, sensitivity is P(+|D)=0.80, and false-positive rate is P(+|not D)=0.10. Bayes’ theorem gives P(D|+)=0.016/(0.016+0.098)=0.14035, about 14.04%. Do not substitute 0.9 for the stated false-positive probability.
''')
worked('P22-F','search','2022 Q4(a)：前向链推理路径','IDAT7215-2022-12考卷.pdf · PDF p.5；ES02',r'''
已知A、B、C、E为真。规则：R1为X且B且E→Y；R2为C且D→Z；R3为A→X；R4为Y且C→W。

步骤：先由R3得X，再由R1得Y，再由R4得W。R2缺D，不能推出Z。最终可新增X、Y、W，若问最终目标则为W。

**English:** Starting from A, B, C and E, fire R3 to derive X. R1 then derives Y from X, B and E. R4 derives W from Y and C. R2 cannot fire because D has not been established. The derived facts are X, Y and W, with W as the final goal along this chain.
''')
worked('NEW-A','cluster','课件补充计算：Apriori、方向与提升度','Week 6-1_Unsupervised Learning.pdf · PDF pp.100–127；自编练习',r'''
六笔交易：T1={A,B,C}，T2={A,B}，T3={A,C}，T4={B,C}，T5={A,B,C}，T6={A}。最小支持计数3、最小置信度70%。

L1：A5、B4、C4，全部频繁。候选二项计数AB3、AC3、BC3，L2全部保留。ABC计数2，不频繁，停止扩展。

AB支持度3/6=50%。A→B置信度3/5=60%，不达标；B→A=3/4=75%，达标。其余强规则为C→A、B→C、C→B，均75%；A→C为60%，不达标。

B→A提升度=(3/4)/(5/6)=0.9，说明高置信度仍可能低于独立基准。强规则在本题只按支持与置信阈值筛选，不因为lift<1就擅自删除。

**English:** Frequent singletons are A(5), B(4) and C(4). All pairs have support count 3, while ABC has count 2 and is pruned. At 70% confidence, B→A, C→A, B→C and C→B qualify, each at 75%. For B→A, lift=0.75/(5/6)=0.9. Confidence and lift answer different questions.
''')
worked('NEW-C','control','课件补充计算：非零初始条件与Euler','Week 10-1-control.pdf · PDF pp.30–38；自编练习',r'''
**Laplace练习：** y″−y=e^(2t)，y(0)=0、y′(0)=1。

(s²Y−1)−Y=1/(s−2)，因此 Y=[1+1/(s−2)]/(s²−1)=1/[(s−2)(s+1)]。

部分分式 Y=(1/3)/(s−2)−(1/3)/(s+1)，反变换 y=(e^(2t)−e^(−t))/3。代回得初值0、1且满足原方程。

**Euler练习：** y′=−2y+u，y0=0，u=1，h=0.1。y[k+1]=0.8y[k]+0.1。前3步为0.1、0.18、0.244。状态更新不是每次都重新用y0。

**English:** Keep the initial-condition term when transforming y″: L[y″]=s²Y−sy(0)−y′(0). This gives Y=1/[(s−2)(s+1)] and y=(e^(2t)−e^(−t))/3. In the Euler example, each new value becomes the input state for the next update.
''')

# Reproduce DL slide's different example, with explicitly checked numerical value.
hs=1/(1+math.exp(-.15)); ps=1/(1+math.exp(-(.5*hs+.3)))
worked('NEW-D','deep','课件例题与真题的反向传播差别','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.15–19；对照2025 Q5(b)',f'''
课件例：x=.5，y=1，隐藏w1=.1、b1=.1，输出wo=.5、bo=.3，学习率.1；隐藏和输出都用sigmoid，损失是BCE。

前向得到z1=.15，a1={hs:.7f}，zo={.5*hs+.3:.7f}，p={ps:.7f}，BCE=−ln(p)≈{-math.log(ps):.7f}。课件p.18标作0.405，与该页参数按所列公式计算的结果不一致，不能解释为普通四舍五入；此处保留核算后的数值和过程。

输出层对zo的梯度是p−y；再乘a1得到wo梯度。隐藏层依次乘旧wo、a1(1−a1)，最后对w1还要乘输入x。

对照：2025题输出无激活且损失½MSE，输出层梯度是z2−y；**sigmoid+MSE** 又是第三种组合，其输出梯度为(p−y)p(1−p)。不要看到“神经网络”就固定套一个梯度。

**English:** The slide uses a sigmoid output with binary cross-entropy, for which ∂L/∂zo=p−y. The 2025 paper uses a linear output and half squared error, for which ∂L/∂z2=z2−y. A sigmoid output with half squared error would instead give (p−y)p(1−p). Identify the activation–loss combination before backpropagating.
''')

C['scope']=[
 '依据本地14份课件/说明文件及三套期末卷整理；知识主干涵盖实际授课PDF，安装截图不逐页翻译。PDF页码按文件顺序计数。',
 '2025期末各小题均有答法或计算；2024重点计算与主要简答已对照；2022用于补充典型贝叶斯和前向链。不是三套试卷逐字官方答案全集。',
 '2022/2024/2025期末历史结构均为2小时、5选4、每题25分。今年结构以本次老师正式通知为准；不要沿用旧期中60分钟及Week6范围。',
 '未获得最后一讲PPT。腾讯会议链接曾取得的自动转写用于定位考核提示，未逐句听校录音；本版知识推导以已取得课件与原卷为依据。',
 '题目模板和计算步骤为自拟参考解答，不是官方评分细则；对课件简化用语、历史题补充、歧义与扫描识别错误均就地标注。'
]
(OUT/'course.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
(OUT/'course-data.js').write_text('window.FINAL7215='+json.dumps(C,ensure_ascii=False)+';\n',encoding='utf8')
print(json.dumps({'cards':len(C['cards']),'templates':len(C['questions']),'worked_sets':len(C['worked']),'verified_backprop':new.tolist(),'state_transfer_verified':True,'kmeans':km},ensure_ascii=False))
