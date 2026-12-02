"""Verified lecture-based final revision. PDF page numbers, not printed slide numbers."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'courses/idat7215/final'
OUT.mkdir(parents=True,exist_ok=True)
C={'code':'IDAT7215','updated':'2026-12-03','title':'期末知识详解与题目解答','modules':[], 'cards':[], 'questions':[], 'worked':[]}
def module(id,title): C['modules'].append({'id':id,'title':title})
def card(id,module,title,source,body,q,zh,en,points):
 C['cards'].append(dict(id=id,module=module,title=title,source=source,body=body.strip()))
 C['questions'].append(dict(id='Q-'+id,card=id,module=module,title=q,source=source,zh=zh,en=en,points=points,origin='课件考点自编；往年同类题见标注'))

module('python','Python 编程与科学计算')
card('PY01','python','程序语言、编译与解释','Week_1_1_Introduction_Programming.pdf · PDF pp.5–12；2025 Q1(a)',r'''
**高阶语言 High-level language** 更接近人的表达，例如 Python、C、Java；**低阶语言 Low-level language** 更接近硬件，例如汇编语言和机器语言。它们区分的是抽象程度。

**编译器 Compiler** 将源程序翻译为另一种代码，常见情况是生成目标代码再执行；**解释器 Interpreter** 在运行时执行程序指令。高阶语言不等于解释执行，C 是高阶语言但通常先编译。汇编语言由 **assembler 汇编器** 转成机器码。

Python 的常见 CPython 实现会先生成字节码，再由虚拟机执行；考试比较语言时，先写“高阶更易读、较易移植；低阶更依赖硬件、控制更直接”，再解释翻译方式。不要写“高阶都解释、低阶都编译”。
''','Compare high-level and low-level languages and explain compilation. 比较高阶、低阶语言及编译。',
'高阶语言用较易读的语法表达算法，通常需要编译器或解释器等执行工具，例如 C 和 Python。低阶语言更接近机器指令并依赖处理器体系结构，例如汇编和机器码。编译器把源代码翻译为目标代码；汇编器将汇编代码翻译为机器码。语言层级与是否采用解释执行是两个不同维度。',
'High-level languages express algorithms using readable abstractions, for example C and Python. Low-level languages are closer to processor instructions and are more hardware dependent, for example assembly and machine code. A compiler translates source code into target code, while an assembler translates assembly into machine code. Language abstraction level and execution strategy are separate distinctions.',
['语言层级','各举例子','compiler / interpreter / assembler','不把高阶与解释执行画等号'])
card('PY02','python','三类错误：能否运行与结果是否正确','Week_1_1_Introduction_Programming.pdf · PDF p.12；2024 Q1(a)',r'''
**语法错误 Syntax error**：代码不符合语法，解析就失败，例如 `if x > 0` 后缺冒号。

**运行时错误 Run-time error**：语法可通过，但运行到某步发生异常，例如 `1/0` 产生 `ZeroDivisionError`，访问不存在的列表索引产生 `IndexError`。

**逻辑错误 Logical error**：程序运行完成，答案却不符合意图。例如求平均值本应 `sum(x)/len(x)`，却写成除以 `len(x)+1`。

读输出题先检查是否报错；不能把报错后的语句继续当作已执行。`try/except` 可以处理选定异常，但不会自动修正算法。
''','Distinguish syntax, run-time and logical errors, with examples. 区分三类错误。',
'语法错误违反语言语法，如 if 后缺冒号；运行时错误发生在执行期间，如除以零；逻辑错误允许程序运行但产生错误结果，如平均值使用错误分母。分别检查语法、异常信息和算法意图。',
'A syntax error violates the language grammar, such as a missing colon after an if statement. A run-time error occurs during execution, such as division by zero. A logical error allows execution but produces an incorrect result, such as using the wrong denominator for an average.', ['定义各1点','各给一个例子','逻辑错误不一定抛异常'])
card('PY03','python','变量、运算与控制流程','Week_1_2_Python_Fundamentals.pdf · PDF pp.10–15,27–40',r'''
变量名引用对象，Python 是 **dynamically typed 动态类型**语言。常见类型是 **int 整数、float 浮点数、str 字符串、bool 布尔值**。`=` 赋值，`==` 比较；`True/False` 大小写不能乱写。

`/` 普通除法，`//` 向下取整除法，`%` 余数，`**` 乘方；例如 `7//2=3`，`-7//2=-4`。字符串 `'2'*3` 是 `'222'`，不是6。

**for** 遍历序列，**while** 在条件成立时重复；**break** 结束最近一层循环，**continue** 跳过本轮剩余部分。`range(1,5)` 产生1、2、3、4，不包含5。

函数由 `def` 定义，`return` 返回值，没有执行 return 就返回 `None`。普通调用中位置参数要放在关键字参数之前：`f(5,b=7)` 可以；`f(a=5,7)` 是语法错误。缩进决定循环、条件和函数的边界。
''','Explain break, continue and return. 区分三种流程控制。',
'break 退出最近一层循环；continue 只跳过本次循环剩余语句并进入下一轮；return 退出函数并可将值交还调用者。它们的作用范围不同。',
'break terminates the innermost loop. continue skips the remaining statements in the current iteration and proceeds to the next iteration. return exits the function and optionally sends a value back to its caller.', ['循环结束','跳过本轮','退出整个函数'])
card('PY04','python','四种容器：不是只背括号','Week_1_2_Python_Fundamentals.pdf · PDF pp.16–26；2024 Q1(b)、2025 Q1(b)',r'''
| 容器 | 表示与特征 | 适合存什么 |
|---|---|---|
| **List 列表** | `[1,2,1]`，有序、可变、可重复 | 需要增删改的一串数据 |
| **Tuple 元组** | `(1,2,1)`，有序、元素引用不可替换 | 固定的一组记录或多个返回值 |
| **Set 集合** | `{1,2}`，元素唯一，无位置索引 | 去重、成员判断 |
| **Dictionary 字典** | `{'name':'Amy'}`，键到值的映射 | 根据名字、编号等键查值 |

**有序 ordered** 指位置或迭代顺序，不是数值已排序。元组不可直接改元素，但若其内部放了列表，该列表自身仍可能改变。集合本身可增删，集合元素必须可哈希。空字典是 `{}`，空集合要写 `set()`。

课件 p.26 把字典写成 unordered；现代 Python 3.7+ 保证字典保留插入顺序。为避免年代问题，比较题优先答“键值映射、键唯一”，不要用旧表推断现代输出顺序。
''','Compare list, tuple and set. 比较列表、元组、集合。',
'列表和元组都是有序序列，可按索引访问且允许重复；列表可变，元组不能直接增删或替换元素。集合存放唯一元素，没有位置索引，适合去重和成员测试。有序不代表按大小排序。',
'Lists and tuples are ordered sequences supporting indexing and duplicate values. Lists are mutable, whereas tuple entries cannot be directly added, removed or replaced. Sets contain unique elements and do not support positional indexing, making them useful for deduplication and membership testing.', ['有序性','可变性','是否重复','访问方式'])
card('PY05','python','索引、负步长切片和排序','Week_1_2_Python_Fundamentals.pdf · PDF pp.17–20；三套期末代码题',r'''
索引从0开始，`a[-1]` 为最后一项。切片 **a[start:stop:step]** 包含起点、不包含终点，按 step 的方向移动索引。

2025 真题先将 `[1,6,3,9,7,8]` 降序排序为 `[9,8,7,6,3,1]`，再做 `[5:2:-2]`：取索引5、3，得到 `[1,6]`。必须先更新列表，再根据索引取值。

**a.sort()** 原地修改列表并返回 `None`；**sorted(a)** 返回新列表。`a=a.sort()` 会让 a 变成 `None`。`reverse=True` 表示降序。

**append([3,4])** 把列表当成一个元素加进去；**extend([3,4])** 将其中两项逐个加进去。列表 `[1,2]*2` 是重复为 `[1,2,1,2]`，不是逐项乘2。
''','How do you solve a sorting-and-slicing output question? 如何做排序加切片输出题？',
'先按代码执行排序，写出当前完整列表；在每项下面标0开始的索引；从切片起点按步长依次取索引，到终点之前停止。负步长表示向左走。sort 原地修改并返回 None，sorted 返回新列表。',
'First apply the sorting operation and write the updated list. Label its indices from zero. Starting at the slice start, move by the specified step and exclude the stop index. A negative step moves backwards. sort modifies a list in place and returns None, whereas sorted returns a new list.', ['执行顺序','起点包含终点排除','步长方向','sort 返回值'])
card('PY06','python','NumPy：数组、形状、逐元素运算','Week2-1_Numpy.pdf · PDF pp.3–18,26–29',r'''
**NumPy 数值数组库** 提供多维数组 **ndarray**。数组的统一数据类型和向量化运算适合批量数值计算。

**ndim** 是轴的数量；**shape** 是每个轴的长度组成的元组；**size** 是元素总数。例如 `np.arange(12).reshape(3,4)` 的 ndim=2、shape=(3,4)、size=12。reshape 前后元素数量不能改变。

**np.arange(start,stop,step)** 按步长产生数值，不含 stop；**np.linspace(start,stop,num)** 指定点数，默认含两端。`np.arange(10)*2` 得 `[0 2 4 6 8 10 12 14 16 18]`。

**a*b** 是逐元素乘法，**a@b** 才是矩阵乘法。**Broadcasting 广播** 使兼容形状一起计算；从右往左比较维度，长度相等或其中一个为1才兼容。例如 (3,1)+(1,4) 得 (3,4)。
''','Explain ndim, shape, size and vectorization. 解释数组属性与向量化。',
'ndim 是维度数，shape 是各维长度，size 是元素总数。例如3×4矩阵的三者分别是2、(3,4)、12。向量化用数组级运算处理多个元素，减少 Python 层逐元素循环的开销；例如 a*2 将数组每项乘2。',
'ndim is the number of dimensions, shape lists their lengths, and size is the total number of elements. For a 3-by-4 array they are 2, (3,4), and 12. Vectorization applies array-level operations to many elements, reducing Python-level loop overhead; for example a*2 multiplies every array element by two.', ['三个属性','reshape 保持总数','向量化含义'])
card('PY07','python','NumPy：轴、配对索引、布尔筛选','Week2-1_Numpy.pdf · PDF pp.16–24,30–42；2025 Q1(c)',r'''
二维数组按 **a[行,列]** 访问。`a[:,1]` 取所有行的第2列，`a[1,:]` 取第2行。

**axis=0** 沿行方向归并，结果每列一个值；**axis=1** 沿列方向归并，结果每行一个值。例如 `[[1,2,3],[4,5,6]]` 的 sum(axis=0)=[5,7,9]，sum(axis=1)=[6,15]。准确理解是“消去哪个轴”，而不是只背“0横1竖”。

**Fancy indexing 花式索引**：`a[[0,1],[1,2]]` 配对取 `(0,1)` 与 `(1,2)`，不是取两个完整行列组成的子矩阵。对 arange(9).reshape(3,3)，结果为 `[1,5]`。

**Masking 布尔筛选**：`a[a>3]` 只保留满足条件的元素。`concatenate` 沿现有轴拼接；`stack` 新增一个轴。`argsort` 返回排序后的索引，不是排序后的数值。
''','Explain axis=0 versus axis=1 and paired indexing. 解释数组求和轴及配对索引。',
'对二维矩阵，axis=0 将各行归并，得到每列的统计值；axis=1 将各列归并，得到每行的统计值。a[row,col] 在两个整数索引数组形状相同时逐对取元素，例如 row=[0,1]、col=[1,2] 取得 a[0,1] 和 a[1,2]。',
'For a two-dimensional array, aggregation over axis 0 combines rows and returns one result per column; aggregation over axis 1 combines columns and returns one result per row. Equally shaped integer index arrays in a[row,col] select paired positions, for example a[0,1] and a[1,2].', ['轴被归并','每列/每行','索引逐对取'])
card('PY08','python','Pandas：表格、标签与位置','Week2-4_Pandas.pdf · PDF pp.10–36；2022 Q1(a)(v)',r'''
**Series 一维带标签数据**；**DataFrame 二维表格**，通常每行是一个 **sample 样本**，每列是一个 **feature 特征**。不同列可以有不同数据类型。

**iloc** 按0开始的整数位置访问，`df.iloc[1,1]` 是第2行第2列。**loc** 按行列标签访问，标签恰好是数字时，也不能把标签与位置混为一谈。

`iloc[0:2]` 不含位置2；`loc['A':'C']` 在常见标签切片情境下包含终点C。`df['age']` 取列；`df[df['age']>=18]` 筛选行。

**head** 看前几行，**info** 看结构与缺失情况，**describe** 看描述统计；**groupby** 按组聚合，**dropna/fillna** 删除/填补缺失值。训练集计算出的填补或缩放参数应再用于验证集，避免信息泄漏。
''','Compare loc and iloc. 区分标签访问与位置访问。',
'loc 使用行列标签，iloc 使用从0开始的整数位置。二者即使在整数索引表中也不等价。iloc 的切片不含终点；loc 常用标签切片包含终点标签。',
'loc selects rows and columns by labels, whereas iloc uses zero-based integer positions. They are not interchangeable even when the labels are integers. iloc slicing excludes the stop position, while ordinary loc label slicing includes the stop label.', ['标签与位置','0开始','切片边界'])
card('PY09','python','Matplotlib 与 SciPy：认清各自用途','Week2-2_Matplot.pdf · PDF pp.3–17；Week2-3_SciPy.pdf · PDF pp.3–22',r'''
**Matplotlib 绘图库**：`plot` 画曲线、`scatter` 画散点、`hist` 画分布、`bar` 画类别比较；还要识别 xlabel、ylabel、title、legend、subplot、show 的作用。

**SciPy 科学计算库** 建立在 NumPy 上，提供专门算法：**integrate** 数值积分/微分方程，**optimize** 优化与求根，**linalg** 线性代数，**interpolate** 插值，**signal** 信号与系统，**stats** 统计，**fft/fftpack** 傅里叶变换。

**Interpolation 插值** 在已知点之间估计值；**curve fitting 曲线拟合** 选择模型参数以贴合数据，噪声存在时通常不要求穿过每个点。**FFT / Fast Fourier Transform 快速傅里叶变换** 将时域信号转换成频域表示，例如从振动信号找主要频率。

课件含旧版本函数名和拼写，考试以函数功能和算法理解为主。不要把 NumPy 当完整机器学习训练框架，也不要把 Matplotlib 当数值求解器。
''','Compare NumPy, SciPy, Pandas and Matplotlib. 四种库分别负责什么？',
'NumPy 提供数值多维数组和向量化运算；SciPy 在此基础上提供优化、积分和信号处理等科学算法；Pandas 提供带标签的表格处理；Matplotlib 用于绘图和可视化。它们可以在同一分析流程中配合。',
'NumPy provides numerical multidimensional arrays and vectorized operations. SciPy builds on NumPy with algorithms for optimization, integration and signal processing. Pandas handles labelled tabular data. Matplotlib produces plots and visualizations. These libraries can be combined in one workflow.', ['数组','科学算法','表格','绘图'])

module('search','人工智能、搜索与专家系统')
card('AI01','search','AI、机器学习、深度学习之间的关系','Week_3_1_Intro to AI.pdf · PDF pp.3–14；Week 4-1_ Intro to ML.pdf · PDF pp.6–13',r'''
**AI / Artificial Intelligence 人工智能** 是使机器执行推理、规划、感知、学习等智能任务的广泛领域。**ML / Machine Learning 机器学习** 从数据或经验学习规律，是 AI 的一部分。**DL / Deep Learning 深度学习** 使用多层神经网络学习表示，是 ML 的一部分。

规则专家系统可以属于 AI 而不依赖机器学习；神经网络不等于全部 AI。传统机器学习常需人工设计特征，深度学习常可从数据中联合学习表示与任务，但通常更依赖数据、计算与调参。

AI 的目标视角还包括 **thinking/acting humanly 像人思考/行动** 与 **thinking/acting rationally 理性思考/行动**。理性指在目标与现有信息下选择合理行动，不是必须模仿人。
''','Explain the relationship between AI, ML and DL. 说明三者关系。',
'人工智能是总领域，机器学习是通过数据或经验改进表现的一类人工智能方法，深度学习是使用多层神经网络的一类机器学习方法。规则专家系统说明人工智能不一定需要从数据学习。',
'AI is the broad field of building intelligent systems. ML is a subset of AI that improves performance from data or experience. DL is a subset of ML using multilayer neural networks to learn representations. A rule-based expert system illustrates that AI does not necessarily require learning from data.', ['包含关系','各自定义','规则系统反例'])
card('AI02','search','搜索问题：状态、路径、代价与启发式','Week_3_1_Intro to AI.pdf · PDF pp.35–44,63–71',r'''
先明确 **initial state 初始状态、actions 动作、transition 状态转移、goal test 目标检验、path cost 路径代价**。**Node 搜索节点** 还可记录父节点和累计代价；同一状态可能经不同路径到达。

**g(n)** 是从起点走到 n 已付出的真实代价；**h(n)** 是从 n 到目标剩余代价的估计。边上的数通常是实际费用，节点旁的数通常是启发值，须看题目说明。

**Frontier/Open list 待扩展集合** 保存已生成但还没扩展的节点。每轮在整个 frontier 中按规则选下一项，不是只比较当前节点的孩子。遇到同一状态的更便宜路径，应更新其 g 和父节点。

评价搜索要看 **completeness 完备性、optimality 最优性、time/space complexity 时间/空间复杂度**。所有“保证最优”的表述都要看边代价、启发函数和重复状态处理条件。
''','What distinguish informed and uninformed search? 有信息与无信息搜索如何区分？',
'无信息搜索仅使用问题定义中的状态、动作、目标和实际路径代价，不使用目标方向的启发估计。有信息搜索额外使用 h(n) 估计离目标的剩余代价，例如贪心搜索和 A*。UCS 使用真实累计代价 g(n)，仍属于无信息搜索。',
'Uninformed search uses only the problem definition, including states, actions, goals and actual path costs. Informed search additionally uses a heuristic estimate h(n) of the remaining cost, as in greedy search and A*. UCS remains uninformed because g(n) is an accumulated actual cost, not a heuristic.', ['是否使用h','UCS不算启发式','各举例子'])
card('AI03','search','BFS、DFS、限深、迭代加深与双向搜索','Week_3_1_Intro to AI.pdf · PDF pp.46–61；2025 Q4(b)',r'''
**BFS / Breadth-first Search 广度优先搜索** 用先进先出队列，逐层扩展。有限分支且目标在有限深度时完备；等步长代价时给出最短路径，但占用大量内存。

**DFS / Depth-first Search 深度优先搜索** 用栈或递归，沿一条分支深入再回退；内存较少，但无界深度或循环可能阻止找到解，也不保证最短路径。

**DLS / Depth-limited Search 深度受限搜索** 限制 DFS 深度，避免无限深入，但目标更深时找不到。**IDS / Iterative Deepening Search 迭代加深搜索** 依次用深度0、1、2…做限深搜索，结合较低内存和浅层解优先。

**Bidirectional search 双向搜索** 同时从起点和终点向中间寻找，需要可表示目标与逆向生成前驱等条件。

树题按题目给的左右顺序。必须说明是在“遍历所有节点”还是“遇到第一个目标就停止”；同名 G、D 可能是不同树节点，不能擅自合并。
''','Compare BFS and DFS. 比较广度优先与深度优先。',
'BFS 使用队列逐层扩展，有限分支下能找到有限深度的解，并在等步长代价时找到最短路径，但内存开销大。DFS 使用栈沿分支深入再回溯，内存较少，但对无限深度或循环不保证完备，也不保证最优。',
'BFS uses a FIFO queue and expands nodes level by level. With finite branching it finds a finite-depth solution and is optimal when step costs are equal, but it uses substantial memory. DFS uses a stack and follows a branch before backtracking. It uses less memory but may fail on infinite paths or cycles and is not generally optimal.', ['队列/栈','层序/深入','最优性条件','内存'])
card('AI04','search','UCS、Greedy 与 A*：下一步到底选谁','Week_3_1_Intro to AI.pdf · PDF pp.51–52,63–74；2024 Q3、2025 Q4',r'''
| 方法 | 排序准则 | 直观含义 |
|---|---|---|
| **UCS / Uniform-cost Search 一致代价搜索** | 最小 g(n) | 已花钱最少 |
| **Greedy best-first 贪心最佳优先** | 最小 h(n) | 看起来离目标最近 |
| **A* search A星搜索** | 最小 f(n)=g(n)+h(n) | 已花的钱加预计还要花的钱 |

贪心可能被“看起来近”误导，不保证最低总费用。非负、适当正下界的步长费用等标准条件下，UCS 能找到最小代价解。A* 的树搜索在 **admissible 可采纳启发式**（h不高估真实剩余代价）等条件下最优；不重开的图搜索通常还要求 **consistent 一致性**：h(n)≤c(n,n')+h(n')。

做图题每轮写“选中节点、g、h、f、父节点”；目标应在被选中取出时结束，不能刚生成目标就停。若 h=0，A* 退化为 UCS。

八数码中 **misplaced tiles 错位块数** 通常不计空格，**Manhattan distance 曼哈顿距离** 为每块到目标位置的横纵距离之和。
''','Compare A* and uniform-cost search. 比较 A* 与 UCS。',
'UCS 按已发生的代价 g(n) 扩展；A* 按 f(n)=g(n)+h(n) 扩展，加入到目标的启发式估计。在满足适当代价和启发函数条件时二者可找到最小代价解，而合适的 h 能让 A* 少探索无关方向。h=0 时 A* 等价于 UCS。',
'UCS expands the node with the smallest accumulated cost g(n). A* expands the node with the smallest f(n)=g(n)+h(n), incorporating an estimated remaining cost. Under appropriate cost and heuristic conditions both can find a least-cost solution, while an informative heuristic can reduce exploration. A* becomes UCS when h(n)=0.', ['g与g+h','h作用','最优性有条件','h=0'])
card('ES01','search','专家系统：知识库与推理引擎如何配合','Week_3_2_Expert_System.pdf · PDF pp.3–16,31',r'''
**ES / Expert System 专家系统** 将特定领域专家知识显式表示，用推理过程给出建议或诊断。知识通常是事实与 IF–THEN 规则，不是必然由训练数据自动学得。

**Knowledge base 知识库** 存事实、经验和规则；**inference engine 推理引擎** 匹配规则并控制推理；**user interface 用户界面** 接收用户信息并展示结论。部分系统另有知识获取、编辑和解释功能。

**Factual knowledge 事实知识** 是广泛认可的领域事实；**heuristic knowledge 启发式知识** 是专家经验性的判断规则。**Knowledge acquisition 知识获取** 常是瓶颈：专家可能难以把经验、常识完整说出来。

优势是知识保存、建议一致、可辅助非专家、规则路径可解释；局限是范围窄、缺乏常识、错误知识导致错误结果、维护成本高、通常不能自动适应变化。
''','State the purpose, components, three advantages and three limitations of expert systems. 专家系统作用、组成与优缺点。',
'专家系统在特定领域模拟专家决策。知识库存事实与规则，推理引擎运用规则，界面支持交流。优点包括提供一致建议、保存专家知识、辅助经验不足的用户；局限包括缺少常识与创造性、依赖知识质量、知识获取及维护昂贵，环境变化后需更新。',
'An expert system supports expert-level decisions in a specific domain. Its knowledge base stores facts and rules, its inference engine applies them, and its interface communicates with users. Advantages include consistent advice, preservation of expertise and support for less experienced users. Limitations include limited common sense, dependence on knowledge quality, and costly knowledge acquisition and maintenance.', ['目的','三个组成','至少三优三缺'])
card('ES02','search','前向与后向链：给事实还是先给目标','Week_3_2_Expert_System.pdf · PDF pp.13–15,38–58；2022 Q4(a)',r'''
**Forward chaining 前向链/数据驱动推理** 从已知事实出发，反复触发 IF 条件满足的规则，将 THEN 结论加入事实集，直到达目标或无新事实。

**Backward chaining 后向链/目标驱动推理** 从待证明的目标出发，找能推出它的规则，再证明该规则的前提；前提继续作为子目标。

例如 A→X；X且B且E→Y；Y且C→W。已知 A、B、C、E，前向推出 X、Y、W。若另有 C且D→Z，但没有D，就不能推出Z。后向证明W时先找Y和C，再证明X、B、E，最后证明A。

**PyKE / Python Knowledge Engine** 将事实和规则分开组织。`family.son_of(son,father,mother)` 的参数顺序有语义，改顺序就改变关系。AND 要所有条件成立，OR 满足一个即可；没证明某事不等于证明其反面。
''','Distinguish forward and backward chaining. 比较前向与后向链。',
'前向链是数据驱动的，从已知事实触发规则并产生新事实；后向链是目标驱动的，从待证明结论反查能支持它的规则，再递归证明前提。前者适合从已有数据发现多个结果，后者适合检验特定假设。',
'Forward chaining is data driven: it starts with known facts and fires rules to derive new facts. Backward chaining is goal driven: it starts with a proposed conclusion and recursively checks the premises of rules that could support it. Forward chaining suits discovering consequences; backward chaining suits testing a specific hypothesis.', ['起点','方向','数据/目标驱动','适用情况'])
card('ES03','search','浅层与深层专家系统：深层不等于深度神经网络','Week_3_2_Expert_System.pdf · PDF p.19；2025 Q4(c)',r'''
**Shallow expert system 浅层专家系统** 主要使用表层经验规则，知道“看到这些症状通常怎么判断”，但未必表示背后的因果机制。

**Deep expert system 深层专家系统** 加入结构、功能和因果模型，可把 **rule-based reasoning 基于规则的推理** 与 **model-based reasoning 基于模型的推理** 结合。例如不仅记住“温度高且流量小→检查泵”，还建模泵、流量和散热之间的作用。

这里的 deep 指知识深度，不是 DL。课件同时列出深层系统使用 A* 的例子；应记为该页的对比描述，不推广成“所有深层系统必须使用 A*”。A* 的最优性也需满足启发式条件。
''','Compare shallow and deep expert systems. 比较浅层和深层专家系统。',
'浅层专家系统主要使用经验性的 IF–THEN 规则，通常不显式表示因果机制。深层专家系统加入领域结构和因果模型，结合规则与模型推理，更能解释系统行为并处理表层规则未直接覆盖的情形。这里的深层指知识表示，并非深度神经网络。',
'Shallow expert systems mainly use surface-level heuristic IF–THEN rules without explicitly representing underlying causal mechanisms. Deep expert systems incorporate structural and causal domain models, combining rule-based and model-based reasoning to explain behaviour and reason beyond directly listed surface rules. Here, deep refers to knowledge representation, not deep neural networks.', ['经验/因果','规则/模型结合','不是DL'])

card('ES04','search','专家系统的构建与不确定知识','Week_3_2_Expert_System.pdf · PDF pp.8,21–31,38–58',r'''
专家系统的开发通常经过 **knowledge acquisition 知识获取**、知识表示与规则编写、推理引擎配置、原型测试、专家反馈与维护。开发者不仅记录结论，还要提取专家依据哪些证据进行判断。

课件的 **MYCIN** 例子通过 IF–THEN 规则处理感染诊断及治疗建议，用 **certainty factor 确定性因子** 表示规则支持结论的程度。某条规则写0.7，表示证据对结论的支持，并不意味着每条规则都必然成立；也不能不加说明地把它当成本课贝叶斯表格题中的全部概率参数。

不确定证据需要结合规则强度进行推理。知识库错误、不完整或环境变化会影响结论，因此必须做验证、更新和领域边界说明。制造业可用于故障诊断与维护，金融可用于贷款建议；不是把不同领域规则随意混成一个万能专家。
''','Describe how an expert system is built and handles uncertain knowledge. 说明专家系统构建及不确定知识。',
'从专家处获取事实与经验，将其表示为规则和领域知识，结合推理引擎与用户界面形成原型，再由专家验证并迭代更新。不确定证据可通过课件MYCIN例子中的确定性因子等机制表示支持强度。系统结论依赖知识与规则质量，需持续维护和明确适用范围。',
'Acquire facts and heuristics from domain experts, encode them as rules and domain knowledge, and build a prototype with an inference engine and interface. Validate it with experts and iteratively refine it. Uncertainty can be represented using support measures such as the certainty factors illustrated by MYCIN. Conclusions depend on knowledge quality, so validation, maintenance and domain limits are essential.', ['获取/表示','原型与验证','不确定性','维护'])

module('ml','监督学习、贝叶斯与模型评估')
card('ML01','ml','三种学习方式与分类、回归、聚类','Week 4-1_ Intro to ML.pdf · PDF pp.22–36；2025 Q3(a),Q4(d)',r'''
**Supervised learning 监督学习** 有输入与正确目标标签。**Classification 分类** 预测离散类别，例如是否有缺陷；**regression 回归** 预测连续数值，例如缺陷面积或房价。

**Unsupervised learning 无监督学习** 没有目标标签，探索数据结构，例如用 **K-means** 按行为把顾客分群。**Clustering 聚类** 得到的簇编号不等于事先定义的真实类别。

**RL / Reinforcement Learning 强化学习** 中，agent 智能体在环境中行动、获得 reward 奖励，学习 policy 策略以提高长期回报。例如机器人通过反馈学习行动。它不是每次输入都配正确答案的监督学习。

**Logistic regression 逻辑回归** 名字带 regression，却常用于分类；**linear regression 线性回归** 通常预测数值。KNN 是监督学习方法，K-means 是无监督聚类，不要因为都有 K 就混淆。
''','Compare supervised, unsupervised and reinforcement learning with examples. 比较三种学习。',
'监督学习从带标签样本学习输入到目标的映射，例如缺陷分类或房价回归。无监督学习在无目标标签的数据中发现结构，例如顾客聚类。强化学习通过行动与环境交互，根据奖励学习策略，目标是提高累积回报，例如机器人导航。',
'Supervised learning learns an input-to-target mapping from labelled examples, such as defect classification or house-price regression. Unsupervised learning discovers structure without target labels, such as customer clustering. Reinforcement learning learns a policy through actions and environmental rewards to maximize cumulative return, such as robot navigation.', ['标签','任务目标','每类一个例子','强化学习累积奖励'])
card('ML02','ml','训练、验证、测试与公平比较','Week 4-1_ Intro to ML.pdf · PDF pp.14–21；2024 Q3(d),Q4(a)；2022 Q3(a)',r'''
**Training set 训练集** 用于拟合参数；**validation set 验证集** 用于选模型和超参数；**test set 测试集** 在流程确定后做最终评估，不能反复拿测试成绩调参。

**K-fold cross-validation K折交叉验证** 将数据分K份，每轮用1份验证、其余K−1份训练，共K轮，汇总验证表现。需要选择模型时在训练数据内交叉验证，再用独立测试集评估。

**Overfitting 过拟合** 是训练表现好但泛化差；**underfitting 欠拟合** 是模型过于简单或训练不足，连主要规律都没学好。减少过拟合可用更多代表性数据、正则化、简化模型、交叉验证等。

往年问 h1 在S1准确率0.7，h2在另一批S2上0.8，能否说h2必然更好？不能直接断言。样本难度和抽样误差不同；应使用相同的代表性测试集或相同交叉验证划分比较，并考虑统计不确定性。

缩放、填补、特征选择等只在训练折拟合，再应用于验证折，这叫防止 **data leakage 数据泄漏**。时间序列需按时间评估，不能随意把未来信息泄漏进过去。
''','Why does 80% versus 70% on different test samples not prove one classifier is better? 不同样本上的准确率如何比较？',
'两个独立测试样本可能难度和类别分布不同，100个样本的结果也有抽样误差，因此不能仅凭0.8与0.7就断定总体优劣。应在相同、有代表性且未用于调参的测试集上比较，或使用相同交叉验证划分，并报告差异的不确定性。',
'Different test samples may differ in difficulty and class distribution, and estimates from 100 observations have sampling uncertainty. Thus 0.8 versus 0.7 alone does not establish general superiority. Compare both models on the same representative held-out test data or identical cross-validation splits, and assess uncertainty in the performance difference.', ['样本不同','抽样误差','同一测试/同折','避免测试集调参'])
card('ML03','ml','线性回归、逻辑回归与数据预处理','Week 4-1_ Intro to ML.pdf · PDF pp.37–75',r'''
**Linear regression 线性回归** 用 y≈wᵀx+b 预测连续结果，常最小化平方残差。残差是真值与预测值的差；回归线不是把相邻数据点连接起来。

**R² / Coefficient of determination 决定系数** 常写为 1−残差平方和/总平方和，衡量相对均值基准的拟合改进；不等于分类准确率，在新数据上也可能为负。

**Logistic regression 逻辑回归** 将线性得分通过 **sigmoid σ(z)=1/(1+exp(−z))** 变成0到1之间的概率，再按阈值分类。概率0.8不是“80%样本一定会被分对”。

距离、梯度等方法往往受量纲影响，**standardization 标准化** 常用 (x−μ)/σ，参数从训练数据估计。不要把类别编码误当成连续数值的大小关系。
''','Compare linear and logistic regression. 比较线性与逻辑回归。',
'线性回归通常预测连续数值，用线性函数拟合目标。逻辑回归通常用于分类，将线性得分经 sigmoid 变成概率，并用阈值决定类别。逻辑回归虽叫回归，但输出任务常是分类。',
'Linear regression usually predicts a continuous value using a linear function. Logistic regression usually performs classification by applying a sigmoid to a linear score to estimate a probability, followed by a decision threshold. Despite its name, logistic regression is commonly a classifier.', ['连续值/类别','sigmoid','概率与阈值'])
card('ML04','ml','混淆矩阵：准确率、精确率、召回率、F1','Week 4-1_ Intro to ML.pdf · PDF pp.71–75；2022 Q4(c)、2024 Q5(c)',r'''
先定义正类，例如“有病”为正。**TP / True Positive 真阳性**=有病且判有病；**FN / False Negative 假阴性**=有病却判没病；**FP / False Positive 假阳性**=没病却判有病；**TN / True Negative 真阴性**=没病且判没病。

| 真实\预测 | 预测正 | 预测负 |
|---|---|---|
| 真实正 | TP | FN |
| 真实负 | FP | TN |

**Accuracy 准确率**=(TP+TN)/(TP+TN+FP+FN)，问总体判对多少。

**Precision 精确率/查准率**=TP/(TP+FP)，问判为正的人里多少真是正。

**Recall 召回率/敏感度**=TP/(TP+FN)，问真实为正的人找出了多少。

**F1-score F1分数**=2PR/(P+R)=2TP/(2TP+FP+FN)，是精确率和召回率的调和平均。**Specificity 特异度**=TN/(TN+FP)。

若99%样本为负，全部猜负也有99%准确率，但召回率为0。因此类别不平衡时不能只看 accuracy。矩阵的行列约定可颠倒，考试必须先读清标签。
''','Define accuracy, precision, recall and F1 using a confusion matrix. 用矩阵解释四个指标。',
'以真实为行为预测为列，矩阵为 [[TP,FN],[FP,TN]]。准确率衡量总体正确比例；精确率衡量预测正类中真实正类的比例；召回率衡量真实正类被检出的比例；F1是精确率与召回率的调和平均。类别不平衡时应结合精确率、召回率和具体代价，不能只看准确率。',
'Using actual classes as rows and predicted classes as columns, the matrix is [[TP,FN],[FP,TN]]. Accuracy=(TP+TN)/N measures overall correctness. Precision=TP/(TP+FP) measures the reliability of positive predictions. Recall=TP/(TP+FN) measures positive-case coverage. F1=2PR/(P+R) is their harmonic mean. Accuracy alone can mislead on imbalanced data.', ['四公式','正类定义','矩阵标签','不平衡问题'])
card('ML05','ml','决策树、随机森林、KNN 与 SVM','Week 4-1_ Intro to ML.pdf · PDF pp.76–85,108–116',r'''
**Decision tree 决策树** 用一连串特征条件分支，最后到类别或数值叶节点。易解释，但深树容易过拟合，样本变化可能改变树结构。

**Random forest 随机森林** 训练多棵有随机性的树，聚合投票或平均。通过样本重采样和随机选特征降低树间相关性，常比单树稳定，但解释性和计算成本有取舍。

**KNN / K-Nearest Neighbours K近邻** 保存训练样本，新样本根据最近K个邻居投票分类或取均值回归。K小易受噪声影响，K大边界平滑但可能欠拟合；距离会受量纲影响，预测时可能较慢。

**SVM / Support Vector Machine 支持向量机** 寻找有较大间隔的分类边界，可通过核处理非线性。关键区分：KNN用邻居已有标签做预测，K-means没有这些标签而是重新形成簇。
''','Why use a random forest instead of a single decision tree? 为什么使用随机森林？',
'单棵树易对训练样本过拟合，预测方差可能较大。随机森林在重采样数据和随机特征子集上训练多棵树，再投票或平均，可降低相关性与方差并改善泛化，但通常更费计算、解释性较弱，也不保证在所有数据上最好。',
'A single decision tree can overfit and have high variance. A random forest trains multiple trees using resampled observations and random feature subsets, then aggregates their votes or predictions. This can reduce correlation and variance and improve generalization, at the cost of additional computation and reduced interpretability.', ['单树过拟合','多树随机性','聚合','取舍'])
card('ML06','ml','贝叶斯：阳性以后到底有多大概率真的有病','Week 4-1_ Intro to ML.pdf · PDF pp.86–95；三套期末均有相关计算',r'''
**Bayes’ theorem 贝叶斯定理**：P(D|+) = P(+|D)P(D) / P(+)。

把分母展开：P(+)=P(+|D)P(D)+P(+|非D)P(非D)。**Prior 先验**=患病率；**likelihood 似然**=有病时测阳性的概率；**posterior 后验**=阳性后有病的概率。

2024题患病率1%，敏感度95%，特异度95%。每10000人中100人有病，其中95阳性；9900人没病，其中495假阳性。阳性共590人，真正有病95人，后验=95/590≈16.10%。

这不是95%，因为疾病少，而健康人多，即使假阳性率仅5%，假阳性总数仍可很大。一定区分 **P(D|+)** 与 **P(+|D)**。

2025灯泡题“test being correct 95%”表述不充分。若依常见命题意图补充假设敏感度=特异度=95%，后验=.019/(.019+.049)=27.94%。只给总体准确率不足以唯一确定后验；答题应写清假设。
''','Explain the base-rate effect in a positive diagnostic test. 为什么阳性不等于95%患病？',
'阳性后的患病概率还依赖患病率。阳性来源包含患病者的真阳性和健康者的假阳性。当患病率很低时，健康人数巨大，假阳性可能多于真阳性。因此应按 P(D|+)=P(+|D)P(D)/[P(+|D)P(D)+P(+|非D)P(非D)] 计算。',
'The probability of disease after a positive result depends on the base rate as well as test performance. Positive results include both true positives and false positives. When disease is rare, the large healthy population can produce many false positives. Bayes’ theorem therefore combines sensitivity, false-positive rate and prevalence rather than equating P(D|+) with P(+|D).', ['条件不能倒置','两类阳性','先验作用','分母全概率'])
card('ML07','ml','朴素贝叶斯：乘什么，为什么叫朴素','Week 4-1_ Intro to ML.pdf · PDF pp.87–107；2024 Q4(b)、2022 Q3(c)',r'''
**Naive Bayes 朴素贝叶斯** 对每个类别 c 计算未归一化分数：**score(c)=P(c)×∏P(xj|c)**，选分数最大的类。若需要具体后验，再用各类分数之和归一化。

“朴素”是假设**给定类别以后，各特征条件独立**；不是声称所有特征在任何情境下都完全独立。

表格题先数每类样本数得到先验，再在每类内统计特征条件概率。某个计数为0会令乘积变0，常用 **Laplace smoothing 拉普拉斯平滑**：二元特征可用 (计数+1)/(该类总数+2)，要说明采用了平滑。

**Gaussian NB 高斯朴素贝叶斯** 常处理连续特征的类条件高斯分布；**Multinomial NB 多项式朴素贝叶斯** 常处理非负计数，如词频；**Bernoulli NB 伯努利朴素贝叶斯** 常处理是否出现的二元特征。
''','Explain naive Bayes and its Gaussian, Multinomial and Bernoulli variants. 解释朴素贝叶斯及三种变体。',
'朴素贝叶斯用贝叶斯定理分类，假设给定类别时各特征条件独立，因此将类先验与各特征的条件似然相乘并比较。高斯型常处理连续特征，多项式型常处理词频等计数，伯努利型处理是否出现等二元特征。',
'Naive Bayes applies Bayes’ theorem with conditional independence of features given the class. It compares class priors multiplied by the class-conditional feature likelihoods. Gaussian NB commonly models continuous features, Multinomial NB models nonnegative counts such as word frequencies, and Bernoulli NB models binary presence-or-absence features.', ['公式与假设','三种数据类型','先验不能漏'])

module('cluster','聚类与关联规则')
card('CL01','cluster','聚类质量、距离与量纲','Week 6-1_Unsupervised Learning.pdf · PDF pp.3–16',r'''
**Clustering 聚类** 希望簇内样本相似、簇间样本不同。它没有预先给定的类别标签；选用的表示、距离和缩放会影响结果。

**Euclidean distance 欧氏距离**=sqrt(Σ(xj−yj)²)，二维就是直线距离；**Manhattan distance 曼哈顿距离**=Σ|xj−yj|，像沿街区行走。**Minkowski distance 闵可夫斯基距离**=(Σ|xj−yj|ᵖ)^(1/p)，p=1、2对应前两者。

**Cosine similarity 余弦相似度**=(x·y)/(||x||||y||)，比较方向；**cosine distance 余弦距离** 常取1−相似度。相似度越大越像，距离越小越像，不能混用方向。

若年龄用“岁”、收入用“元”，收入数值可能主导距离；可先用训练数据的尺度标准化。距离为零不代表两个对象在业务意义上完全相同，只表示当前特征表示相同。
''','What makes a good clustering result and why does distance matter? 聚类质量如何判断？',
'好的聚类通常具有高簇内相似度和低簇间相似度。距离决定如何衡量相似，进而影响簇的形状和成员。欧氏距离比较绝对位置，余弦相似度比较方向；不同量纲可能支配距离，因此需按问题合理选择表示、度量和缩放。',
'Good clustering typically has high within-cluster similarity and low between-cluster similarity. The distance measure determines what counts as similar and affects cluster shape and membership. Euclidean distance reflects absolute separation, whereas cosine similarity emphasizes direction. Feature scales must be considered because large-scale features can dominate distance.', ['簇内/簇间','距离影响结果','尺度'])
card('CL02','cluster','K-means：每一轮都必须先分配再更新','Week 6-1_Unsupervised Learning.pdf · PDF pp.17–34；2022 Q4(b)、2024 Q5(a)',r'''
**K-means K均值聚类** 预先选K个中心。每轮两步：①根据当前中心，将所有点分给最近中心；②每簇求坐标均值，得到新中心。重复至成员/中心不再变化或达到迭代上限。

目标是减小 **SSE / Sum of Squared Errors 簇内平方误差和**：Σ每点到所属中心的平方距离。比较最近中心时可比较平方距离，不用逐个开根号。

**一轮 iteration/epoch** 在此手算题指“一次完整分配 + 一次中心更新”。不要在同一轮里刚分一个点就改中心，否则变成另一算法。记录每轮成员和新中心，不能只报最后结果。

优势：简单、快速、易扩展。局限：需K，受初始中心、异常值和尺度影响；更适合近似紧凑球状簇，可能陷入局部最优。**Elbow method 肘部法** 比较K与SSE，找改善开始变缓的拐点；不保证总有唯一明显拐点。
''','Describe K-means and its limitations. 说明K均值步骤与局限。',
'先选K个初始中心，将每个样本分给最近中心，再将每簇中心更新为成员均值，重复至收敛或达到上限。它最小化簇内平方距离和，简单高效；但需要预先指定K，并对初始化、异常值和尺度敏感，不适合所有形状和密度的簇。',
'Choose K initial centroids, assign each observation to its nearest centroid, and update each centroid to the mean of its assigned observations. Repeat until convergence or an iteration limit. K-means minimizes within-cluster squared distances and is simple and efficient, but requires K and is sensitive to initialization, outliers, scaling and cluster geometry.', ['初始化','分配','更新均值','重复','局限'])
card('CL03','cluster','层次聚类：single-link 与 complete-link','Week 6-1_Unsupervised Learning.pdf · PDF pp.44–91；2024 Q5(b)、2025 Q3(c)',r'''
**Hierarchical clustering 层次聚类** 形成嵌套的簇。**Agglomerative 凝聚式** 从每个点一个簇开始，逐步合并最近两簇；**divisive 分裂式** 从一个大簇逐步拆开。

**Single-link 单连接**：两簇距离取跨簇点对的最小距离，d(A∪B,C)=min(d(A,C),d(B,C))，容易形成链状簇。

**Complete-link 全连接**：两簇距离取跨簇点对的最大距离，更新时用 max；偏好紧凑簇，对某些远离点较敏感。

**Average-link 平均连接** 用跨簇点对的平均距离。**Dendrogram 树状图** 的合并高度等于当时采用的簇间距离；在某高度横切，可得到不同簇数。

优点：展示多尺度关系、无需在开始就锁定K。缺点：时间/内存成本较高、受度量和连接准则影响，早期错误合并通常不可撤销。若出现并列最小值，说明自己的并列处理约定。
''','Explain hierarchical clustering with advantages and disadvantages. 解释层次聚类优缺点。',
'凝聚式层次聚类从单点簇开始，按指定簇间距离反复合并最近两簇，生成树状图。优点是展示嵌套结构，可之后通过切树选择簇数；缺点是计算和内存开销较大、对距离与连接方式敏感、已做的合并通常不可逆。',
'Agglomerative hierarchical clustering starts with singleton clusters and repeatedly merges the closest pair under a chosen linkage criterion, producing a dendrogram. It reveals nested structure and allows the number of clusters to be chosen later by cutting the tree. Limitations include computational and memory costs, sensitivity to distance and linkage, and generally irreversible merges.', ['逐次合并','树状图','无需开始定K','成本/不可逆'])
card('CL04','cluster','其他聚类方法：硬分配、软分配、密度与模型','Week 6-1_Unsupervised Learning.pdf · PDF pp.11,92–93',r'''
**Hard clustering 硬聚类** 每个点只属于一个簇；**soft/fuzzy clustering 软/模糊聚类** 给出多个簇的隶属程度，而非直接宣称一个类别。

**Density-based clustering 基于密度聚类** 连接高密度区域，并用稀疏区域分隔簇，可识别非球状结构与噪声，但不同密度或高维数据可能造成困难。

**Model-based clustering 基于模型聚类** 假设数据由若干统计分布组成，再估计各分布参数和成员概率。例如高斯混合模型可以给出软分配；其分布假设不一定适合全部数据。

重点是知道每种方法用什么来定义簇，不需把每个名称都背成没有联系的术语。
''','Compare centroid-, density- and model-based clustering. 比较三种聚类思路。',
'中心型方法按离中心的距离分组，例如K均值；密度型方法连接高密度区域并隔开稀疏区域，适合不规则形状但受密度差异影响；模型型方法假设若干概率分布并估计它们的参数，可给出软分配，但依赖模型假设。',
'Centroid-based methods group points by distance to representative centres, as in K-means. Density-based methods connect dense regions separated by sparse areas and can capture irregular shapes, but varying densities are challenging. Model-based methods estimate a mixture of probability distributions and can provide soft assignments, subject to distributional assumptions.', ['按中心','按密度','按概率模型'])
card('CL05','cluster','关联规则：支持度、置信度、提升度','Week 6-1_Unsupervised Learning.pdf · PDF pp.94–103',r'''
**Association rule 关联规则 X→Y** 表示出现X的交易中，Y也倾向出现；不是因果证明。X是 **antecedent 前件**，Y是 **consequent 后件**。

**Support 支持度** s(X)=包含X的交易数/N；规则X→Y的支持度为 s(X∪Y)。**Confidence 置信度**=s(X∪Y)/s(X)=P(Y|X)。**Lift 提升度**=confidence/s(Y)=s(X∪Y)/(s(X)s(Y))。

例如100笔交易，40笔有面包、50笔有牛奶、30笔两者都有。面包→牛奶的支持度30%，置信度75%，提升度1.5；反向置信度为60%，不是75%。

提升度>1表示比独立基准更常共现，=1表示该组合频率符合独立，<1表示负关联。高置信度可能只是后件本来就很常见，故要结合提升度。
''','Define support, confidence and lift. 定义并解释三个关联规则指标。',
'规则X→Y的支持度为同时含X与Y的交易比例；置信度为含X的交易中也含Y的比例；提升度为置信度除以Y本身的支持度，衡量相对独立基准的共现增强。置信度有方向性，关联不等于因果。',
'For X→Y, support is the fraction of transactions containing both X and Y. Confidence is the fraction containing Y among those containing X. Lift is confidence divided by the support of Y, measuring co-occurrence relative to independence. Confidence is directional, and association does not establish causation.', ['三公式','方向性','独立基准','不等于因果'])
card('CL06','cluster','Apriori：先找频繁项集，再生成规则','Week 6-1_Unsupervised Learning.pdf · PDF pp.104–127',r'''
**Apriori 先验算法** 利用性质：若一个项集频繁，则其每个子集也频繁；反过来，含有不频繁子集的候选项集可以剪掉。

手算步骤：①统计所有单项支持计数，保留满足最小支持的 L1；②连接产生候选 C2、剪枝、计数得 L2；③继续生成更大项集；④对频繁项集拆分前后件，算置信度，保留满足阈值的规则。

若题给最小支持“2笔”，用计数比较；若给40%，先换成交易比例或所需笔数。频繁项集不等于强规则，后者还要检查最小置信度。不能因为一对商品没达到阈值就删掉各自单项。
''','Explain the Apriori principle and algorithm. 解释先验性质及算法步骤。',
'频繁项集的所有子集也必须频繁，因此候选项集只要含不频繁子集就能被剪枝。算法由频繁单项开始，迭代连接、剪枝并统计支持度来找更大频繁项集，再生成规则并用最小置信度筛选。',
'Every subset of a frequent itemset must also be frequent. Therefore a candidate containing an infrequent subset can be pruned. Apriori starts with frequent single items, repeatedly joins and prunes candidates and counts support to find larger frequent itemsets. It then generates rules and filters them using minimum confidence.', ['子集性质','连接/剪枝/计数','先项集后规则'])

module('control','控制系统：建模、PID 与稳定性')
card('CT01','control','闭环结构：设定值、误差、控制器、对象、反馈','Week 10-1-control.pdf · PDF pp.11–18',r'''
**Reference/set point 设定值 r(t)** 是希望达到的目标；**output 输出 y(t)** 是实际结果；**feedback 反馈** 是测得并送回比较点的输出信息。

**Error detector 误差检测器** 计算 e(t)=r(t)−反馈；**controller 控制器** 根据误差产生控制输入 u(t)；**plant/process 被控对象/过程** 接受输入后发生实际变化。

温控例子：目标25°C→比较实际温度→控制器决定加热功率→房间温度改变→传感器送回新温度。加热功率是输入，温度是输出，房间是对象，不能把传感器当控制器。

**Open-loop 开环** 不用输出反馈修正控制动作，简单便宜但难抵抗未知扰动。**Closed-loop 闭环** 根据输出反馈调整，可抑制扰动，但更复杂，反馈设计不当会振荡甚至失稳。闭环不是天然稳定。
''','Compare open-loop and closed-loop control with an example. 比较开环闭环。',
'开环控制不根据实际输出修正动作，例如仅按定时器加热；结构简单、便宜，但扰动或对象变化会产生误差。闭环将测得输出与设定值比较，根据误差修正，例如恒温器；可改善扰动抑制与精度，但增加成本且可能出现稳定性问题。',
'Open-loop control does not correct its action using the measured output, as in timer-based heating. It is simple and inexpensive but sensitive to disturbances and plant changes. Closed-loop control compares feedback with a reference and acts on the error, as in a thermostat. It can improve accuracy and disturbance rejection, but adds complexity and may create stability problems.', ['是否反馈','例子','优缺点','不保证稳定'])
card('CT02','control','确定/随机、线性/非线性、连续/离散','Week 10-1-control.pdf · PDF pp.19–23；2022 Q2(c)、2025 Q2(a)',r'''
**Deterministic 确定性系统** 在模型参数、输入和初始条件完全相同的情况下给出同样的轨迹。**Stochastic 随机系统** 包含随机噪声、扰动或参数，同样设置下不同试次可能有不同轨迹，需要用分布或统计量描述。

画示意图时，确定系统多次试验的曲线重合；随机系统画几条围绕均值波动的曲线并标注均值。未知不等于随机，确定也不等于输出恒定。

**Linear 线性系统** 满足叠加原理（可加性和齐次性）；y²、sin(y) 等通常引入非线性。**Time-invariant 时不变** 参数和规律不随时间平移而改变；常系数模型通常是典型例子。

**Continuous-time 连续时间** 用微分方程，**discrete-time 离散时间** 用按采样时刻更新的差分方程。确定/随机、线性/非线性等是不同分类维度，可同时存在。
''','Compare deterministic and stochastic control systems, including sketches. 比较确定与随机系统并说明配图。',
'确定性系统在相同输入、初始条件和参数下产生相同输出；随机系统包含随机因素，同样条件的输出可能随试次变化。图中确定系统画重合轨迹，随机系统画多个波动轨迹及均值。随机系统需用概率分布、均值或方差等描述。',
'A deterministic system produces the same output for the same input, initial conditions and parameters. A stochastic system includes random influences, so repeated trials may produce different trajectories. Sketch overlapping repeated trajectories for the deterministic case, and several fluctuating trajectories with a mean for the stochastic case. Describe the latter using distributions or statistical moments.', ['相同条件','随机影响','图示','统计描述'])
card('CT03','control','从物理图到微分方程：质量—弹簧—阻尼','Week 10-1-control.pdf · PDF pp.25–31,47–49；2025 Q2(d)',r'''
对质量 **m mass**，位移 **q(t) displacement**，阻尼 **b damping coefficient**，弹簧刚度 **k spring constant**，输入力 **F(t) force**，先统一正方向，再由牛顿定律写：

**m q″ + b q′ + kq = F(t)**。

各项分别是惯性项、阻尼项、弹簧回复力项。q是位移，q′是速度，q″是加速度。若力向右为正，弹簧和阻尼力通常反向，因此移项后左边是加号。

选择状态 x1=q、x2=q′，则 x1′=x2，x2′=−(k/m)x1−(b/m)x2+(1/m)F。输出若为位移，y=x1；若问速度，y=x2。不要混淆物理阻尼b和状态空间输入矩阵B。

**RLC 电路** 同样可建模。以电容电压 vc 为输出时：LC vc″+RC vc′+vc=vin。先根据题目输出和电路连接列定律，不是所有RLC都无条件套此式。
''','Derive a state-space model for a mass–spring–damper system. 推导质量弹簧阻尼模型。',
'由力平衡得 m q″+b q′+kq=F。令 x1=q，x2=q′，则 x1′=x2，x2′=−k/m·x1−b/m·x2+F/m。矩阵 A=[[0,1],[-k/m,-b/m]]，B=[[0],[1/m]]；若输出位移，C=[1,0]，D=0。',
'Newton’s law gives m q″+b q′+kq=F. Choose x1=q and x2=q′. Then x1′=x2 and x2′=−(k/m)x1−(b/m)x2+F/m. Thus A=[[0,1],[-k/m,-b/m]], B=[[0],[1/m]], C=[1,0] and D=0 for displacement output.', ['物理方程','状态定义','A/B','C取决于输出'])
card('CT04','control','离散化：为什么微分方程能变成逐步更新','Week 10-1-control.pdf · PDF pp.30–31',r'''
计算机按离散时刻更新。对 **y′=ay+bu**，用 **forward Euler 前向欧拉法** 近似 y′(tk)≈(y[k+1]−y[k])/h，得到 **y[k+1]=(1+ha)y[k]+hb u[k]**，h是步长。

例：y′=−2y+u，h=0.1，y[0]=0，恒定u=1，则 y[1]=0.1，y[2]=0.8×0.1+0.1=0.18。

**Backward Euler 后向欧拉法** 在下一时刻计算右端，通常要解隐式方程；**midpoint 中点法** 用中点斜率改善近似。步长影响精度与数值稳定性，不是随意越大越好。

此例连续系统 a=−2 稳定，但前向欧拉更新系数是1−2h，若其绝对值大于1，离散计算会发散。一般 a<0 时需 |1+ha|<1 才有该离散标量系统的渐近稳定性。
''','Use forward Euler to discretize y′=ay+bu. 用前向欧拉离散化。',
'以步长h近似 y′≈[y(k+1)−y(k)]/h，并在当前时刻计算ay+bu，得 y(k+1)=(1+ha)y(k)+hb u(k)。该方法简单，但步长影响误差和数值稳定性，连续稳定不保证任意步长的离散模型稳定。',
'Approximate y′ at the current step by [y(k+1)−y(k)]/h. Evaluating ay+bu at step k gives y(k+1)=(1+ha)y(k)+hb u(k). Forward Euler is simple, but its accuracy and numerical stability depend on the step size; continuous-time stability does not guarantee stability for every discrete step size.', ['差商','更新式','步长影响'])
card('CT05','control','拉普拉斯与传递函数：先写零初始条件','Week 10-1-control.pdf · PDF pp.32–41；2024 Q2(b)',r'''
**Laplace transform 拉普拉斯变换** 将时间微分变成s域代数：L[y′]=sY−y(0)，L[y″]=s²Y−sy(0)−y′(0)。存在初始条件时不能直接用sY替换导数。

**Transfer function 传递函数 G(s)=Y(s)/U(s)** 是线性时不变系统在**零初始条件**下的输入输出比，不是时域 y(t)/u(t)。

例如 y″+3y′+2y=u，零初始时 (s²+3s+2)Y=U，因此 G=1/(s²+3s+2)。非零初始会额外影响输出，但不是把它加入传递函数定义。

负反馈中 Y=G(R−HY)，移项得 **Y/R=G/(1+GH)**。串联传递函数相乘，并联按符号相加；正反馈分母为1−GH。看清反馈号，不可机械背一个式子。
''','Define a transfer function and derive it from a differential equation. 定义并推导传递函数。',
'传递函数是线性时不变系统在零初始条件下，输出拉普拉斯变换与输入拉普拉斯变换之比。将微分方程变换到s域，零初始时用s的幂替换导数，整理Y与U的系数并求Y/U。它描述输入输出动态，不包含非零初始状态引起的额外响应。',
'For a linear time-invariant system, the transfer function is the ratio Y(s)/U(s) under zero initial conditions. Apply the Laplace transform to the differential equation, replace derivatives with powers of s under those conditions, collect the coefficients of Y and U, and form their ratio. Responses due to nonzero initial conditions are treated separately.', ['LTI','零初始','变换整理','输入输出比'])
card('CT06','control','状态空间：状态、输入、输出分别放哪里','Week 10-1-control.pdf · PDF pp.42–50；2024 Q2(a)',r'''
**State 状态** 是配合未来输入、足以确定系统未来行为的当前信息。n阶微分方程常选输出及其前n−1阶导数作n个状态。

**State-space representation 状态空间表示**：x′=Ax+Bu，y=Cx+Du。若状态n维、输入m维、输出p维，则A为n×n，B为n×m，C为p×n，D为p×m。

例：q‴+5q″+3q′+2q=u。取 x=[q,q′,q″]ᵀ，A=[[0,1,0],[0,0,1],[-2,-3,-5]]，B=[0,0,1]ᵀ。**若输出 y=q′**，C=[0,1,0]，不是[1,0,0]；D=0。

状态空间便于表示内部变量、非零初始状态和多输入多输出。传递函数偏重输入输出关系。满足对应条件时二者可描述同一系统，不是状态空间天然“更准确”。

从状态空间到传递函数（零初始）：**G(s)=C(sI−A)⁻¹B+D**。同一系统可通过不同状态选择得到不同A、B、C矩阵。
''','Compare state-space and transfer-function representations. 比较状态空间与传递函数。',
'传递函数在零初始条件下描述s域输入输出关系；状态空间用一阶方程描述内部状态及输出，可直接纳入初始状态并方便处理多输入多输出。同一系统可有不同状态坐标表示，零初始下G=C(sI−A)⁻¹B+D将两者联系起来。',
'A transfer function describes the s-domain input–output relationship under zero initial conditions. State space describes internal states and outputs using first-order equations, directly accommodates initial states and handles multiple inputs and outputs conveniently. Different state coordinates may represent the same system. Under zero initial conditions, G=C(sI−A)⁻¹B+D relates the two descriptions.', ['内部/外部关系','初始条件','MIMO','转换式'])
card('CT07','control','PID：现在的误差、积累的误差、变化的误差','Week 10-1-control.pdf · PDF pp.51–71；2024 Q2(d)、2025 Q2(c)',r'''
**PID / Proportional–Integral–Derivative 比例—积分—微分控制**：u(t)=Kp e(t)+Ki∫e(τ)dτ+Kd de/dt。控制器传递函数为 **Gc(s)=Kp+Ki/s+Kd s**。

**P 比例** 看当前误差，常加快响应，但增益过大可能增大超调、振荡；单独P不普遍保证零稳态误差。**I 积分** 看累积误差，可在适当稳定条件下消除相应的稳态偏差，但过强会增加超调和失稳风险。**D 微分** 看误差变化率，常改善阻尼、减小超调，但对测量噪声敏感。

**Rise time 上升时间** 是响应上升到目标附近的速度指标；**overshoot 超调** 是越过最终目标的程度；**settling time 调节时间** 是进入并保持在允许误差带内所需时间；**steady-state error 稳态误差** 是长期目标与输出的差。

课件设计顺序：先观察开环响应→P改善上升时间→D改善超调→I消除稳态误差→协调调Kp、Ki、Kd。若PI足够，不必强行用齐PID。这些是一般设计倾向，不是每种对象下的绝对单调规律。
''','What is PID and what are the design tips? 什么是PID，如何设计？',
'PID将当前误差、误差积分和误差变化率加权组合。先检查开环响应，加入P改善上升时间，按需要加入D减小超调、增加阻尼，再加入I消除稳态偏差，最后协调调节三种增益。增益过大会引起振荡或失稳，D还会放大噪声。保持满足性能要求的最简单控制器。',
'A PID controller combines proportional, integral and derivative actions: u=Kp e+Ki∫e dt+Kd de/dt. First inspect the open-loop response. Use P to improve rise time, D where needed to improve damping and overshoot, and I to remove steady-state offset. Tune the gains together and check stability. Excessive gains can cause oscillation, and derivative action amplifies noise. Use the simplest adequate controller.', ['PID公式','P/I/D作用','课件设计顺序','取舍与稳定性'])
card('CT08','control','零点、极点、阶数及 proper 的边界','Week 10-1-control.pdf · PDF pp.73–80；2022 Q2(c)、2025 Q2(b)',r'''
**Zero 零点** 是约分后分子的根；**pole 极点** 是分母的根。**s-plane s平面** 横轴实部、纵轴虚部，极点常用×，零点用○。根要带负号：s+8=0→s=−8。

传递函数的 **order 阶数** 通常是约分后分母的次数（计极点重数）。零极点消去可能隐藏内部状态，单靠输入输出传递函数不能排除隐藏不稳定模态。

**Proper 正则/真有理** 的标准定义是分子次数≤分母；**strictly proper 严格真有理** 是分子次数<分母；**improper 非真有理** 是分子次数>分母。课件p.73把严格小于称proper，把其余称improper，这是简化用语；答到等阶时应注明标准定义与课件用语差异，不把等阶无条件判错。

2025原图：G=(s+8)(s+14)/[s(s+4)(s+10)]。零点−8、−14；极点0、−4、−10；阶数3，严格真有理。扫描文字提取可能把8误读成S，已按原图核实。
''','Define zeros, poles, order, proper and improper transfer functions. 定义极零点、阶数及正则性。',
'零点是分子多项式的根，极点是分母多项式的根，先检查公因子消去；传递函数阶数是约分后分母次数。标准定义：分子次数不超过分母为proper，小于为strictly proper，大于为improper。课件p.73将小于的情形直接称proper，作答应注明使用的定义。',
'Zeros are roots of the numerator and poles are roots of the denominator after relevant common-factor cancellation. The transfer-function order is the degree of the reduced denominator. In standard terminology, proper means numerator degree no greater than denominator degree; strictly proper means strictly smaller; improper means greater. The slide uses proper for the strictly smaller case.', ['根','阶数','次数比较','课件用语差异'])
card('CT09','control','稳定性：课件的临界稳定与BIBO要分清','Week 10-1-control.pdf · PDF pp.77–87；2024 Q2(c)、2025 Q2(b)',r'''
对连续时间线性系统，**所有极点实部<0**，相应模态会衰减；**存在实部>0的极点**，有增长模态；**虚轴上的简单极点**且其余都在左半平面，零输入响应可能有不衰减但有界的模态，课件称 **marginally stable 临界稳定**。虚轴重极点不能直接套此结论。

**BIBO / Bounded-Input Bounded-Output 有界输入有界输出稳定** 要求每一个有界输入都产生有界输出。无隐藏问题的有理传递函数要所有极点严格在左半平面才满足。单个阶跃响应有界不等于已证明对所有有界输入稳定。

2025题的极点0、−4、−10：按课件极点图口径写“有一个原点简单极点，临界稳定”；更精确地补充“不是渐近稳定，也不是BIBO稳定”。原点极点的积分作用可让恒定输入产生持续增长。

课件p.85–87将 1/(s+3) 直接反变换得 exp(−3t)，这是**冲激响应 impulse response**；若真求单位阶跃响应要乘1/s，结果为(1−exp(−3t))/3。不要把这两个响应混为一谈。
''','Explain stability using poles and distinguish it from BIBO stability. 根据极点说明稳定性并区分BIBO。',
'所有极点在左半平面时模态衰减；右半平面有极点则不稳定；只有简单虚轴极点而其余在左半平面时，课件称临界稳定，其零输入响应可能有界但不衰减。BIBO要求所有有界输入对应有界输出，故传递函数存在未消去的虚轴极点时不满足BIBO。单位阶跃与冲激响应需分别计算。',
'Strictly left-half-plane poles give decaying modes; a right-half-plane pole indicates instability. Simple imaginary-axis poles with the remaining poles strictly left can give bounded, non-decaying zero-input modes, called marginal stability in the slides. BIBO stability instead requires bounded output for every bounded input; an uncancelled imaginary-axis pole fails this requirement. Step and impulse responses must be distinguished.', ['三类极点','简单虚轴条件','BIBO所有有界输入','2025临界不等于BIBO'])

module('deep','深度学习与反向传播')
card('DL01','deep','神经元、全连接网络与非线性','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.3–12；2025 Q5(a)',r'''
一个神经元先算 **z=wᵀx+b**，再算 **a=φ(z)**。**Weight 权重** 控制输入贡献，**bias 偏置** 平移得分，**activation function 激活函数** 引入非线性。

**MLP / Multilayer Perceptron 多层感知机** 有输入、隐藏、输出层。**Fully connected network 全连接网络** 中相邻两层的神经元全部连接；**Dense layer 稠密层** 是其常见实现。

如果每层都只是线性变换，多层相乘仍可化成一个线性变换；增加层数也不能表达非线性边界。因此激活函数的目的不是单纯把值缩小，而是提高表达非线性关系的能力。

本卷FCN明确表示 **Fully Connected Network**；其他文献也可能用 FCN 表示 Fully Convolutional Network 全卷积网络，读题时必须看全称。
''','Why are nonlinear activation functions needed? 为什么需要非线性激活？',
'若各层只有线性变换，多层组合仍相当于一个线性变换，无法仅靠加深网络学习复杂非线性边界。非线性激活使网络能表示更复杂的输入输出关系。权重和偏置通过训练学习，激活函数则规定每层得分如何变为输出。',
'A composition of linear transformations is still linear, so stacking linear layers alone cannot represent complex nonlinear decision boundaries. Nonlinear activations allow the network to model more complex relationships. Weights and biases are learned during training, while the activation specifies how a neuron transforms its pre-activation score.', ['线性复合仍线性','非线性表达','z与a'])
card('DL02','deep','激活函数与损失函数：先看输出任务','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.11–17,34–36',r'''
**Sigmoid**：σ(z)=1/(1+exp(−z))，输出(0,1)，导数 a(1−a)。**tanh 双曲正切** 输出(−1,1)。**ReLU / Rectified Linear Unit 修正线性单元**=max(0,z)，正区间导数1，负区间0。

二分类常用单个sigmoid输出和 **BCE / Binary Cross-Entropy 二元交叉熵**：−[y ln(p)+(1−y)ln(1−p)]。多类别互斥分类常用 **softmax** 概率与类别交叉熵。普通数值回归常可用线性输出与 **MSE / Mean Squared Error 均方误差**。

**MAE / Mean Absolute Error 平均绝对误差** 对大残差惩罚较MSE温和；**Huber loss Huber损失** 在小误差用平方、大误差用近似线性，兼顾平滑和鲁棒。

2025题明确 L=½(y−z2)²，输出是线性z2。不可额外套sigmoid或把½漏掉；课件例子是输出sigmoid+BCE，因此梯度形式不同。两题都能用链式法则，不能直接互抄中间公式。
''','How should activation and loss match the prediction task? 激活与损失如何配对？',
'二分类常用sigmoid和二元交叉熵；互斥多分类常用softmax和类别交叉熵；无范围限制的数值回归常用线性输出与MSE。实际题目若指定激活和损失，必须按题目求导。例如线性输出配½(y−z)²时，输出层误差是z−y，不需乘sigmoid导数。',
'Binary classification commonly uses sigmoid with binary cross-entropy; mutually exclusive multiclass classification uses softmax with categorical cross-entropy; unrestricted numerical regression commonly uses a linear output with MSE. Always follow the specified architecture and loss. For a linear output and ½(y−z)², the output derivative is z−y, with no sigmoid derivative factor.', ['三任务配对','题目优先','线性MSE导数'])
card('DL03','deep','反向传播：从损失沿链条往回乘','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.15–19；2025 Q5(b)',r'''
**Forward propagation 前向传播** 先算预测与损失；**backpropagation 反向传播** 用链式法则算每个参数影响损失的梯度；**gradient descent 梯度下降** 用 θnew=θold−η∂L/∂θ 更新，η是 **learning rate 学习率**。

一输入、一隐藏sigmoid、线性输出：z1=w1x+b1；a1=σ(z1)；z2=w2a1+b2；L=½(z2−y)²。

令 δ2=z2−y，则 ∂L/∂w2=δ2a1，∂L/∂b2=δ2；δ1=δ2·w2·a1(1−a1)，∂L/∂w1=δ1x，∂L/∂b1=δ1。

所有梯度先用同一组旧参数算完，再同时更新。不要先改w2再拿新w2算隐藏层梯度。若输出为sigmoid+BCE，则输出层对其pre-activation的导数简化为p−y；若sigmoid+MSE则还需乘p(1−p)。

**Epoch 轮次** 是完整用过训练数据一次；**batch 批次** 是一次更新用的样本组；一次epoch可能有多次参数更新。试卷单样本题的一次epoch就是一次这样的更新。
''','Explain backpropagation and gradient descent. 解释反向传播与梯度下降。',
'前向传播计算各层得分、激活、预测和损失；反向传播从损失出发用链式法则计算各参数梯度；梯度下降再按参数新值=旧值−学习率×梯度更新。应先用旧参数完成整组梯度再更新，并按题目实际激活和损失求导。',
'Forward propagation computes layer scores, activations, predictions and loss. Backpropagation applies the chain rule from the loss backwards to obtain parameter gradients. Gradient descent updates each parameter using θnew=θold−η∂L/∂θ. Compute the gradients using the same old parameter values before updating, and differentiate the activation and loss actually specified.', ['前向','反向链式','梯度下降','同时更新'])
card('DL04','deep','训练问题：梯度、初始化、归一化与优化器','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.34–43',r'''
**Vanishing gradients 梯度消失** 使前层梯度过小、学习缓慢；**exploding gradients 梯度爆炸** 使梯度过大、训练不稳。饱和激活、深层连乘等可能造成这些现象。

**Glorot/Xavier 初始化** 与 **He 初始化** 根据层规模调整初始权重尺度；He常配ReLU。**Batch normalization 批归一化** 在训练时对批内激活归一化，再学习尺度γ与平移β；它不等于对输入数据做一次标准化。

**Gradient clipping 梯度裁剪** 限制梯度大小，常用于抑制爆炸。**SGD / Stochastic Gradient Descent 随机梯度下降** 用样本/小批量估计梯度；**momentum 动量** 积累更新方向；**Adam / Adaptive Moment Estimation 自适应矩估计** 利用梯度一阶、二阶矩信息调节更新。

学习率过大可能振荡发散，过小可能收敛很慢；**learning-rate schedule 学习率调度** 随训练阶段调整学习率。**Hyperparameter 超参数** 如层数、学习率、批量大小在训练前选或通过验证调优，不是梯度直接学出的权重。
''','How can vanishing or exploding gradients be addressed? 如何缓解梯度消失与爆炸？',
'可结合适合的激活函数、Xavier/He初始化与归一化来改善梯度传播；梯度裁剪可限制爆炸。还应合理选学习率和优化器，监测训练损失与梯度。不同措施解决的问题不同，不能把裁剪说成恢复消失梯度的通用方法。',
'Appropriate activations, Xavier/He initialization and normalization can improve gradient propagation. Gradient clipping can limit exploding gradients. A suitable learning rate and optimizer are also important, and training loss and gradients should be monitored. Clipping limits large gradients; it does not generally restore vanishing gradients.', ['消失/爆炸','对应措施','学习率'])
card('DL05','deep','防过拟合：正则化、Dropout、早停、数据增强','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.33,44,55',r'''
**L1 regularization L1正则** 加权重绝对值惩罚，倾向稀疏；**L2 regularization L2正则** 加权重平方惩罚，抑制过大权重。

**Dropout 随机失活** 训练时随机屏蔽部分单元，减少对特定单元组合的依赖；推理时使用相应的完整网络与缩放约定，不是让推理结果一直随机丢单元。

**Early stopping 早停** 监测验证表现，在不再改善时停止并通常恢复最佳参数；不能依据测试集反复决定何时停。

**Data augmentation 数据增强** 用保持标签语义的变换增加训练变化，如适当裁剪和亮度变化。并非所有翻转旋转都有效，例如把数字6翻转成9可能改变标签。**Max-norm 最大范数约束** 限制权重向量范数。
''','State methods for reducing neural-network overfitting and how they work. 说明神经网络防过拟合方法。',
'L1/L2惩罚限制模型复杂度；Dropout在训练时随机屏蔽单元，减少共同适应；早停根据验证集停止，避免继续拟合训练噪声；数据增强通过保持标签语义的变化增加有效训练多样性。最终效果需用独立数据检验。',
'L1/L2 penalties constrain model complexity. Dropout randomly suppresses units during training to reduce co-adaptation. Early stopping uses validation performance to stop before further fitting training noise. Label-preserving data augmentation increases effective training diversity. Generalization must still be checked on independent data.', ['四方法','如何起作用','验证而非测试'])
card('DL06','deep','CNN与全连接：局部感受野和权重共享','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.45–56；2025 Q5(a)',r'''
**CNN / Convolutional Neural Network 卷积神经网络** 用局部卷积核在输入上滑动提取特征，输出 **feature map 特征图**。**Receptive field 感受野** 指某单元能看到的输入区域。

**Local connectivity 局部连接** 让每个输出单元只看一个小区域；**weight sharing 权重共享** 让同一卷积核在不同位置使用同一组参数。相比把图像展平后全连接，这保留空间结构并显著减少参数。

**Filter/kernel 卷积核** 学习特定局部模式；一个输出通道对应一组跨输入通道的核。**Stride 步长** 决定移动间隔；**padding 填充** 调整边界与输出尺寸。

**Pooling 池化** 如max/average pooling按局部区域取最大/平均，常用于降采样，一般不含学习权重。卷积的平移等变性不等于对任意平移、旋转都绝对不变。

典型流程：图像→卷积+激活→池化→后续特征层→分类输出。**ResNet / Residual Network 残差网络** 用跳跃连接帮助训练较深网络；课件还举LeNet、AlexNet、Inception。
''','Compare fully connected networks and CNNs. 比较全连接与卷积网络。',
'全连接层将当前层每个神经元与前层所有输入连接，图像常需展平。CNN使用局部感受野和在各位置共享的卷积核，保留空间结构并减少参数，适合图像特征提取；池化可降采样。全连接层较通用，但直接处理大图像时参数较多。配图画全连接的密集连线，以及同一小卷积核在图像上滑动。',
'A fully connected layer links every neuron to every input from the previous layer, often after flattening an image. A CNN uses local receptive fields and convolutional filters shared across spatial positions, preserving spatial structure and reducing parameters. Pooling can downsample feature maps. Dense layers are general purpose but can be parameter intensive for large images. Sketch dense all-to-all connections versus a shared sliding local filter.', ['全连接','局部连接','共享参数','空间结构','配图'])
card('DL07','deep','卷积输出尺寸与参数量：不要把神经元数当权重数','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.47–53',r'''
标准无膨胀卷积单个空间轴：**Wout=floor((W−F+2P)/S)+1**。W为输入尺寸、F核尺寸、P每侧填充、S步长；输出通道数等于卷积核个数K。

输入 W×H×Cin，每个核有 F×F×Cin 个权重，若含偏置再加1。**总可训练参数=(F²Cin+1)K**；共享权重不乘输出位置数。

课件p.50的输入27×27×3、核3×3、P=1、S=2、K=16，输出14×14×16。参数=(3×3×3+1)×16=448。输出单元数14×14×16=3136，不等于参数量。

课件p.51在共享参数计算中换成11×11×3，得到5824；这与前一页3×3不是同一个核设置，不能照搬到p.50的例子。若题中采用11×11，才代入11。
''','How do you calculate convolution output size and trainable parameters? 如何计算卷积输出和参数量？',
'分别对高宽计算 floor((W−F+2P)/S)+1；输出通道数为核数K。若含偏置，参数量=(F²Cin+1)K。参数共享意味着每个核只存一组权重，不随输出空间位置重复计数。例如27×27×3输入、3×3核、P1、S2、16核得14×14×16，参数448。',
'For each spatial axis, compute floor((W−F+2P)/S)+1. The output channel count equals the number of filters K. Including one bias per filter, the parameter count is (F²Cin+1)K. Shared weights are counted once per filter, not once per output position. A 27×27×3 input with 3×3 filters, P=1, S=2 and K=16 yields 14×14×16 and 448 parameters.', ['输出公式','通道','共享','含偏置'])
card('DL08','deep','RNN、LSTM与时间序列','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.59–67',r'''
**RNN / Recurrent Neural Network 循环神经网络** 的当前隐藏状态结合当前输入与上一步状态，例如 ht=φ(Wx xt+Wh ht−1+b)。它沿时间展开并共享参数，适合序列而不是只看独立单张数据。

普通RNN难以学习很长时间依赖。**LSTM / Long Short-Term Memory 长短期记忆网络** 用记忆状态与门机制控制信息保留、写入和输出，帮助捕捉较长期依赖，但不保证解决所有长序列问题。

课件用过去56天乘客量预测下一时刻或未来两周。**Single-step 单步预测** 输出下一个值；**multi-step 多步预测** 输出多个未来值，可直接输出序列或迭代预测。

序列训练要确保训练时间早于验证/测试时间。CNN擅长局部空间结构，RNN/LSTM擅长顺序依赖，MLP处理固定长度特征；实际可组合使用。
''','Compare CNN, RNN and LSTM and explain a time-series application. 比较网络并说明时间序列应用。',
'CNN通过局部卷积和共享权重提取空间模式；RNN将隐藏状态沿时间传递以处理序列；LSTM加入门控记忆以改善普通RNN的长期依赖困难。例如用过去56天乘客量预测未来一天或两周，训练评估应按时间划分以避免未来信息泄漏。',
'CNNs extract local spatial patterns with shared filters. RNNs pass hidden states across time to process sequences. LSTMs add gated memory to address difficulties in learning long-term dependencies. For example, the previous 56 days of ridership can predict the next day or two weeks, using chronological train–validation–test splits to avoid future leakage.', ['空间/序列','LSTM门控','预测例子','时间划分'])
card('DL09','deep','Keras/TensorFlow训练流程：看懂代码每步在做什么','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.20–33,54,63–67',r'''
**TensorFlow** 是机器学习计算框架；**Keras** 提供组织层、模型与训练流程的高阶接口。课件用 Fashion-MNIST 服饰图片分类、房价回归和乘客量序列演示。

顺序流程：准备数据→按任务缩放/变形→定义模型层→**compile** 指定optimizer、loss、metrics→**fit** 用训练数据学习→**evaluate** 在独立数据评估→**predict** 输出预测→保存模型。

**Sequential 顺序模型** 适合单一路径堆叠；**Functional API 函数式接口** 支持多分支、多输入多输出和共享层。输入shape一般不含批次维；图像卷积通常保留高、宽、通道，Dense则按特征维计算。

对Fashion-MNIST十类任务，最后10个softmax输出表示各类概率；稀疏整数标签与one-hot标签应选匹配的交叉熵。回归输出不能因为课件某个示例就统一套分类softmax。
''','Describe a neural-network training workflow in Keras. 说明训练代码流程。',
'准备数据并划分训练验证测试集，定义模型及输入输出形状，compile指定优化器和损失，fit训练并监测验证表现，流程确定后evaluate测试，predict生成预测并保存模型。分类或回归的输出激活、标签编码与损失函数必须匹配。',
'Prepare and split the data, define the model and its input/output shapes, compile it with an optimizer and a suitable loss, and fit it while monitoring validation performance. After model selection, evaluate on held-out test data, predict new outputs and save the model. Output activation, label encoding and loss must match the task.', ['数据','建模','compile/fit','evaluate/predict','任务匹配'])

card('DL10','deep','图像分类、目标检测与分割：输出粒度不同','Week-9-1 -Intro to Deep Learning.pdf · PDF pp.57–58',r'''
**Image classification 图像分类** 给整张图一个或多个类别标签，例如“图中有猫”。**Object detection 目标检测** 还要给出物体的位置，常用 **bounding box 边界框** 表示，例如框出图中每只猫并标类别。

**Segmentation 图像分割** 将输出细化到像素区域，例如标出猫身的每个像素，而不仅是矩形框。检测和分割可有多个对象，也不等于只预测一个全图标签。

课件列出 **YOLO / You Only Look Once** 和全卷积网络等视觉模型示例。YOLO通常用于目标检测；不要因为名字在相邻图片出现，就把所有模型都认成同一种输出任务。

**Fully Convolutional Network 全卷积网络** 也常缩写FCN，但2025比较题明确问的是 **Fully Connected Network 全连接网络**。同一个缩写需要根据全称、结构与任务辨认。
''','Distinguish image classification, object detection and segmentation. 区分图像分类、检测和分割。',
'分类预测整张图的类别；检测预测物体类别及位置，常用边界框；分割预测像素所属区域或类别。三者输出粒度依次更细。课件中的YOLO是检测模型例子；全卷积网络中的FCN不能与题目所说全连接网络FCN混淆。',
'Image classification predicts labels for an entire image. Object detection predicts object classes and locations, commonly as bounding boxes. Segmentation assigns regions or class labels at pixel level. These tasks differ in output granularity. YOLO is an example of an object detector. The acronym FCN for fully convolutional networks must be distinguished from fully connected networks in the exam question.', ['图级','框级','像素级','缩写依语境'])

module('extra','往年补充与课件边界')
card('EX01','extra','产品开发与物联网：历史考题补充','About_IDAT7215.pdf · PDF pp.5–7；2022 Q1(b)、2024 Q4(d)；未找到本学期对应详细讲义',r'''
本地总纲列出产品开发与 **IoT / Internet of Things 物联网** 等高级技术，但现有文件中未发现对应详细授课页。以下用于覆盖历史题，不标成老师本学期已经逐点讲过。

通用 **new product development 新产品开发** 流程可写：识别用户需要与机会→产生并筛选概念→系统及细节设计→原型与测试改进→生产准备及上市→反馈迭代。不同教材阶段名称不同，不能冒充该课指定原话。

IoT 将带传感/执行能力的物理对象通过网络连接到数据处理与应用。常见三层架构：**perception 感知层** 采集或执行，**network 网络层** 传输数据，**application 应用层** 提供服务。例如温度传感器→无线网络→温控监测应用。

历史卷出现不等于今年必考，但不能沿用旧资料“期中不考所以期末也不考”的删除逻辑。
''','What is IoT and its three-layer architecture? 什么是物联网及其三层结构？',
'物联网使可感知或执行的物理对象通过网络连接并交换数据。感知层负责采集或执行，例如温度传感器；网络层负责连接和数据传输；应用层利用数据提供监测、控制等服务。此题来自2024往年卷，当前本地仅总纲提及IoT，属于历史题补充。',
'The Internet of Things connects sensing or actuating physical objects through networks to exchange and use data. The perception layer senses or acts, for example through temperature sensors. The network layer provides connectivity and data transport. The application layer delivers services such as monitoring and control. This is a historical-paper supplement; detailed current slides were not located.', ['IoT定义','三层名称与职责','来源边界'])

def worked(id,module,title,source,body):
 C['worked'].append(dict(id=id,module=module,title=title,source=source,body=body.strip(),origin='往年卷自拟参考解答，非官方评分标准'))

# Numerical worked solutions are appended by the build/verification script.
if __name__=='__main__':
 (OUT/'course.json').write_text(json.dumps(C,ensure_ascii=False,indent=2),encoding='utf8')
 print(len(C['cards']),len(C['questions']))
