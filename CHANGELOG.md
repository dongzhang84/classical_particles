# 变更记录

主线（P1）每完成一步记一条：做了什么、得到什么、还欠什么，以及对应的提交。最新的在最上面。更早的工作（2026 年 9–10 月的笔记和路线图）见 `git log`。

---

## 2026-12-14

### 形式化边界短文：5.1 调整"出发点不是本质区别"的位置

- 这句原在第二段开头，先下结论再讨论。改为第二段先讨论数学公理与物理假设，段末再说"所以出发时的假设并不是本质的区别，本质的区别在推导内部"，第三段直接从"在数学中，每一步……"开始。中文版同步。

### 形式化边界短文：5.1 按讨论重写，5.2 去重

- 5.1 改为五段：开头的问句；出发点不是本质区别（物理理论从建模假设出发，假设可能不描述自然，但理论作为理论仍可正确，如同非欧几何，结果是否从假设推出与数学同形）；本质区别在推导内部（数学每一步须从写明的前提推出，物理推导途中引入新假设：截断、ansatz、选规范、按约定归属、在已证明范围之外使用匹配展开，这些选择正当但常未写明）；所以需要独立验证（形式证明管已覆盖的步骤并迫使前提显露，但触及不到未形式化大计算中的选择，定义也是专门写的，独立重算让未规定之处的不同选择表现为不一致，以半径被固定和规范自由度未写明为例，依赖图把暴露的假设记为节点）；结论（数学原则上能闭合，剩下的是工作量，物理不能闭合不是因为不可靠，而是推导允许也需要途中的选择，验证的任务是把它们都显式化）。原"方法清单"和"Physlib 缩小差距"的内容不再放在 5.1。
- 5.2 第三层中"定义在数学中不存在对不对的问题"一句改为指向 5.1，只保留二阶正则场定义不同的例子。中文版同步。英文 31 页、中文 30 页，无 Overfull，无未定义引用。

### 形式化边界短文：5.1 一句措辞

- "A physical derivation starts from assumptions of a different kind." 改为 "A physical theory is usually built from assumptions of a different kind."，中文"物理推导从另一种假设出发"改为"物理理论的建立一般需要从另一种假设出发"。

### 形式化边界短文：5.1 开头按用户的句子改写

- 5.1 首段改为："为什么一篇数学论文可以用 Lean 进行形式化检验，形成一个完整的闭环？本节讨论为什么数学论文可以这样做，而物理论文却不行，需要用不同的方法来验证。差别首先在于前提。"英文版对应。两版无 Overfull。

### 形式化边界短文：第 5 节调换顺序，物理与数学一节扩充

- 5.1 改为 Physics and mathematics 并扩充：先讲前提的不同（数学公理为确定对象而规定、只需自洽，物理假设是对真实系统的建模陈述、可能出错，既不是公理也不是定理），再讲检验方式的不同（公理不检验，物理假设靠推论检验：极限、精确解、数值模拟、观测），再讲这不等于推导不可靠（可靠性分两部分：从假设到结果每一步正确，由形式证明与重算确立；假设描述系统，由检验推论确立；形式化只管前者），然后是方法与定义来源两点差别，最后数学缺口是工作量、物理无法闭合。
- 原 5.1 移为 5.2，标题由"形式化在哪里停止"改为 Limitations of formalization（形式化的局限性），内容不变。5.3 展望不变。结构段相应调整顺序。中文版同步。两版无 Overfull。

### 形式化边界短文：第 5 节讨论三小节写成

- 5.1 形式化在哪里停止：保留表（62 个非 Lean 节点按九类障碍计数）和三层图，正文按三层归纳：有限代数（18 个大计算，指向 3.2）、有限代数之外的数学（已知分析与几何 8、场空间对称性 3、数值 5、近似 1，受工具与时间限制）、形式证明无法解决的一层（定义 5、模型假设与归属规则 5、综合与解释 8，以二阶正则场的不同定义为例），文献 9 个分布三层，结论：前两层会随库进入 Lean，第三层靠推论评判。原逐类九段压缩，删去前文已讲的内容。
- 5.2 物理与数学：三点差别改为对象、方法（含未构造的数学如相互作用量子场论）、定义的来源（数学取自审核过的库，物理为问题专写，这也是重算在物理中有用的原因），并写明数学的缺口是工作量、原则上可完整形式化，物理无法从头到尾闭合，有意义的问题是哪些部分经过验证。
- 5.3 展望：现有三个方向（建库、命名前提、AI 自动形式化）都在把更多物理放进证明助手，本文方向以依赖图为第一步、与之互补且从库中受益，这一步可由 AI 自动化（提出依赖图草稿、按节点分派检查、输出报告），原四条报告建议改为这份报告应包含的四个部分。
- 中文版同步。英文 31 页、中文 30 页，无 Overfull，无未定义引用。

### 形式化边界短文：第 5–8 节合为第 5 节讨论

- 原第 5 节（其余结论为何在 Lean 之外）、第 6 节（物理与数学）、第 7 节（报告建议）降为第 5 节 Discussion 的三个小节：5.1 Where formalization stops（形式化在哪里停止）、5.2 Physics and mathematics、5.3 Outlook（展望）。第 6 节为 Conclusion。本次只调整结构和结构段，各小节正文尚未改写，待逐节讨论。中文版同步。两版无 Overfull，无未定义引用。

### 形式化边界短文：原第 5 节并入第 4 节为 4.5

- "What the checks found" 由独立一节改为第 4 节的 4.5，开头改为承接 4.1–4.4，并加一句计数：九条错误中四条由独立重算发现、一条由 Lean 发现，其余分别来自审阅推导脚本、自算文献结果、编写规格和通读终稿。错误表和三点观察不变。第 4 节开头段补一句"最后一小节列出检查发现的错误"，结构段相应合并。后续各节编号减一（第 5 节为其余结论为何在 Lean 之外，第 6 节物理与数学，第 7 节报告建议，第 8 节结论）。中文版同步。英文 31 页、中文 30 页，无 Overfull，无未定义引用。

### 形式化边界短文：4.4 精确解检验按同样结构重写

- 4.4 改为六段：核心依赖（自己的链，不经过近区方法，一阶检验 46 个节点、二阶切分检验 4 个），假设（二阶检验不依赖近区方法的任何假设，只依赖取自文献的精确解和提取正则场的约定，一阶检验继承 4.1 的三条），独立重算（5 个），Lean（5 个：不变量形式与表面引力为常数、B1 闭合形式、Bonnor 极限、近极端拉氏量），未覆盖的两项（提取正则场是约定、近极端结论无余项估计），总结（独立确认一阶，二阶排除朴素切分但挑不出唯一的二阶奇异场，这是问题本身的物理）。原三段内容全部吸收。中文版同步。英文 31 页、中文 30 页，无 Overfull，无未定义引用。

### 形式化边界短文：第 4 节按四条结论各一小节

- 第 4 节标题改为 "The four results followed through the graph"（"沿依赖图跟踪四条结论"），开头段改为逐一跟踪四条结论，删去"第二条已在 3.1 讲过"一句。新增 4.2 没有诱导偶极（29 个上游节点，代数部分与分析部分，只依赖三条标准前提，一阶链外 3 个重算节点及那次盲算发现的归属错误，Lean 证明代数部分，唯一性属于分析）。原 4.2 二阶运动改为 4.3，原 4.3 精确解检验改为 4.4，二阶一节中诱导偶极改为指向 4.2。结构段相应改为"四条主要结论"。中文版同步。英文 31 页、中文 30 页，无 Overfull，无未定义引用。

### 形式化边界短文：4.2 二阶运动按四个问题重写

- 4.2 改为六段：核心依赖（真空 38、电真空 43 个上游节点，显式方程 50 个，一阶链的延长加上没有诱导偶极、P 规范、质量不变三样输入），假设（真空同 4.1 的三条，电真空多两条归属假设，是论文自己的物理假设，不能检查但有部分检验，即只含背景的项不为零且其 MP 检验显示依赖约定），独立重算（14 个，其中 8 个在一阶链之外），Lean（显式方程 12 条定理及 g00 三阶系数、m=3 条件、交叉项证书、质量通量，保证显式方程是检验体方程的完整展开），未覆盖的关键三项（P 规范、近区无局部力、偶极解唯一性），总结（真空中验证程度同一阶，电真空还以两条归属假设为条件，这是物理问题而非检查问题）。诱导偶极只作为输入提及，留待单独一节。图 8 保留。中文版同步。英文 31 页、中文 29 页，无 Overfull，无未定义引用。

### 形式化边界短文：4.1 讲清三条假设的性质

- 4.1 第二段改写：推导建立在三条假设之上，它们不是验证能检查的对象，它们不是形式理论中的公理，而是物理假设，规定小黑洞如何建模，推导从它们出发，验证检查的是从前提到结论的每一步，不是前提本身，它们是该方法的标准前提。中文版同步。两版无 Overfull。

### 形式化边界短文：4.1 按四个问题重写

- 4.1 改为六段：核心依赖（42 个上游节点、主链与式 (2) 矩阵形式）、三条假设（未被证明，是该方法的标准前提，结论对满足前提的解族成立）、8 个独立重算节点及其做法、15 个 Lean 节点覆盖从矩阵到式 (1) 的每一步代数（含纯规范检验，Lean 以矩阵为给定、由重算判断矩阵）、其余 19 个节点及其中最关键的四个、总结（在这类推导所能达到的程度上得到验证：计算全部独立重算、代数全部在 Lean，且通过三项与推导方式无关的检验：已知极限、精确解、纯规范检验）。原 4.1 的内容全部保留并重新组织，删去"比形式证明弱得多"一句。中文版同步。英文 30 页、中文 29 页，无 Overfull，无未定义引用。

### 形式化边界短文：总表收紧，中文版第 16 页不再留白

- 表 5 固定为 [H] 后，在中文版第 16 页放不下，整块移到下一页，第 16 页下半留白。表 5 只有单行数字，局部收紧行距（extrarowheight 2pt、arraystretch 1.25），首列加宽到 5.6cm 以免换行，表高变小。现在中文版表 5 正好填满第 16 页下部，英文版表 5 在第 17 页、4.1 紧接其后开始，两版都在 4.1 之前，无留白。其他表的间距不变。中英两版无 Overfull。

### 形式化边界短文：总表固定在 4.1 之前

- 表 5 原为浮动体，中文版被排到图 7 和 4.1 之后。加载 `float` 宏包，表 5 改为 `[H]`，固定在第 4 节开头段之后、4.1 标题之前。中英两版重新编译，无 Overfull。

### 形式化边界短文：第 4 节开头加总表

- 第 4 节开头段末加一句引出新表 5 `tab:results`：对 2.3 的每条主要结论（一阶方程、没有诱导偶极、二阶真空、二阶电真空、精确解一阶检验、精确解二阶切分检验），按证据状态统计其上游节点（含自身）。数字由依赖图数据算出。表放在开头段之后的页底。4.1 的写法待讨论。中文版同步。英文 30 页、中文 29 页，无 Overfull，无未定义引用。

### 形式化边界短文：图 7 恢复原来的大小

- 上一步为了让图 7 挤进第 17 页把它缩到 0.9 倍版心宽、改为页顶浮动，结果仍放不进第 17 页，图却变小了。恢复为原来的整页浮动、整版心宽度。4.1 开头先引出图 7 的文字修改保留。图本身和其他图都没改。英文版图 7 在第 18 页，中文版在第 17 页。

### 形式化边界短文：4.1 开头先引出 42 节点图

- 4.1 开头改为"这条路径通向第一条结论，图 7 画出了它的全貌"，并把 42 个上游节点的统计（15 个 Lean、8 个重算……19 个不在任何机械检查之内）从 4.1 末尾移到开头。图 7 由整页浮动 [p] 改为页顶 [!t]、宽度 0.9 倍版心，放在 4.1 标题之后，从第 19 页提前到第 18 页，即 4.1 开始那一页的下一页（第 17 页已被 3.3 的结尾和第 4 节开头占满，放不下这张近整页的图）。中文版同步。两版无 Overfull。

### 形式化边界短文：图 3 图例移出图外，流程图居中铺满

- 图 3 的图例原先作为 graphviz 节点与最上一层节点同排，排在最左边，把下面的节点推到右侧，左边留下大片空白。改为图例单独输出为 `figures/lim_legend.pdf`（两行各三项），在 LaTeX 中放在流程图上方居中；流程图本身不含图例，标签按每行约 16 字符换行，使宽高比与版面匹配，铺满版心宽度并居中。图 4、图 7 不变。中英两版重新编译，无 Overfull。

### 形式化边界短文：图 3 的图例改为两列

- 图 3 收窄标签后，图本身变窄，而图例三列一行、字号 16，比图还宽，整张图按图例的宽度缩放，图被挤在右侧。图 3 的图例改为两列三行，不再比图宽，图铺满版心宽度，版面缩放比例由 0.54 增到约 0.58（最初为 0.48）。图 4、图 7 不变。中英两版重新编译，无 Overfull。

### 形式化边界短文：完整依赖图的字放大一些

- 图 3、图 4 的节点间距收紧（nodesep 0.08→0.06、ranksep 0.20→0.14），节点标签按更窄的宽度换行（第一部分每行约 13 字符、第二部分约 16 字符，不拆单词），使图的长宽比更贴合页面；插图高度上限图 3 由 0.86 提到 0.90 版心高、图 4 由 0.82 提到 0.92。版面上的缩放比例约从 0.48 增到 0.54（图 3）、从 0.49 增到 0.53（图 4），字号约大 10%。中英两版重新编译，无 Overfull。

### 形式化边界短文：依赖图图例精简并放大

- 去掉图例中的"heavy border"和"dashed"两项（图注里仍有说明），只留六种证据状态的彩色圆点，排成对齐的两行各三项（起始定义、假设、文献 / 论文中的论证、独立重算、Lean 定理）。图例字号放大，比节点标签略大。三张图重新生成，中英两版重新编译。

### 形式化边界短文：三张依赖图顶部加图例

- 图 3、图 4（完整依赖图两页）和图 7（一阶方程上游 42 个节点）在图顶加两行图例：六种证据状态各一个彩色圆点（取节点边框色）加文字，再加"heavy border: main result"，图 4 另加"dashed: node of part 1"。图注里的颜色说明保留。图例由新的 `figcode/lim_legend.py` 统一生成，`lim_fig_graph.py`、`lim_fig_fullgraph.py` 调用它。中英两版重新编译，无 Overfull。

### 形式化边界短文：第 4 节改为"沿依赖图跟踪三条结论"

- 节标题由 "Three paths through the derivation" 改为 "Three results followed through the graph"（中文"沿依赖图跟踪三条结论"），开头新增一段：第 3 节讲工具，本节跟踪 2.3 的第 1、3、4 条结论，三条路径分别代表重算与 Lean 接力、Lean 检了公式但物理结论靠前提、与方法无关的检验揭示形式化去不掉的界限；第 2 条已在 3.1 作为拆分例子。
- 小节改名并点明对应结论：4.1 一阶运动（从系数矩阵到运动方程），4.2 二阶运动（显式方程），4.3 精确解检验。
- 3.1 末尾"一阶方程有 42 个上游节点"一段和 42 节点图移到 4.1；"二阶结果有 43 个上游节点、两条归属假设"一句并入 4.2。4.2 指向 3.3 的 jet 与截断代数。4.3 改讲证据链（不变量形式和 B1 在 Lean，一阶检验、B2 和两种切分经重算，剩余量闭合式是归纳的），再说明比值 B 与正则场规则的区别，结尾界限一段保留，不再重复 2.3 已述的结论。
- 结构段第 4 节的描述相应改写。中文版同步。英文 29 页、中文 28 页，无 Overfull，无未定义或重复标签。

### 形式化边界短文：3.3 四种技术各加白话说明

- jet：段首说明 jet 是场在一点的值和前几阶导数，是微分几何的标准工具，把一点处的场方程变成有限个数之间的代数关系；段尾点明 Lean 看不到这些数来自光滑解。截断代数：说明 Mathlib 有多项式环及其商，但我们直接把它定义为三个实数、乘法舍去 λ³ 项。证书：改写为先说明何时需要证书（从给定等式推出目标，Lean 不擅长找组合），证书即外部找到的组合系数或消元步骤，错了检查就失败，是验证计算机代数结果的标准做法，Mathlib 的 polyrith 同理。条件定理：段首加定义。中文版同步。两版无 Overfull。

### 形式化边界短文：表 3 改写分工逻辑，脚注写明式号，取消附录 A

- 表 3 不再逐节点列名，改为四列（步骤种类、检查方式、例子、节点数）讲清分工：符号计算 19 个和数值计算 5 个用独立重算，有限代数（含两个化为一点处代数的计算）35 个用 Lean，Lean 陈述所用定义另以已知解检验、随机数值检验和审阅核对，其余 38 个见第 6 节。正文引出句相应改为"概括各类步骤如何检查"。
- 脚注写明例外是文献 [30] 的式 (57)。
- 原附录 A 只有一句话和一张表，删去附录，把"五次重算"表移进 3.2（现表 4），正文引用改为该表，结构段删去附录 A 的介绍，原附录 B、C 改为 A、B。
- 中文版同步。英文 29 页、中文 28 页，无 Overfull，无未定义引用，pdflatex 也通过。

### 形式化边界短文：3.2 开头重写，新增表 3（重算与 Lean 的逐节点分工）

- 3.2 开头换成三段：回答第二个问题，重算的内容原则上都能进 Lean（唯一例外，即由六组精确结果归纳的二阶剩余量闭合公式，放脚注），没进是因为 Mathlib 和 Physlib 都缺所需定义（近区场的 Laurent 多项式乘角向结构表示、其上的 Einstein–Maxwell 方程及忠实性证明、角向投影）且结果有成千上万项需证书；独立重算与 Lean 检查的东西不同，数学里定义来自社区审核的库所以缺口小，物理里把问题写成定义最容易出错，重算检查的正是这一步，项目中重算发现的错误更多；两者接在一起用，Lean 节点的薄弱点另有检查。
- 新增表 3 `tab:split`：按推导的六个部分逐节点列出 24 个重算节点和 35 个 Lean 节点，同一行的重算输出是 Lean 定理的输入。原表 3–5 顺延。
- 中文版同步。英文 30 页、中文 29 页，无 Overfull，无未定义引用。

### 形式化边界短文：3.2 开头说明大计算为何不进 Lean

- 3.2 原来直接从"重算了五次"开始，没交代为什么大计算靠重算。开头新增一段：大计算是有限代数，原则上能进 Lean，但需要 Mathlib 没有的定义（近区场的 Laurent 多项式乘角向结构表示、作用其上的场方程、角向投影）并证明它们表示场方程，这本身是一个库，属于 Physlib 这类项目在建的东西。它回答的是第二个问题（输入是否算对），这个问题已由独立重算回答，形式检查会加强答案但不改变物理结论依赖的前提。中文版同步。两版无 Overfull，无未定义引用。

## 2026-12-13

### 形式化边界短文：3.1 压缩

- 3.1 正文从约 1020 词压到约 850 词：诱导偶极的例子只留"代数部分进 Lean、唯一性属于分析，所以是两个节点"；内容种类不再逐一列举；删去最长链和被依赖最多节点的统计；删去各部分节点数；"依赖图的演变"并入构建过程一段。中文版同步。英文 28 页、中文 27 页，无 Overfull。

### 形式化边界短文：完整依赖图拆成两页

- 一页的完整依赖图字只有 3–4 磅看不清，按方案 B 拆成两页：图 3（竖排）是解族、近区结构、系数矩阵和一阶推导，53 个节点；图 4（横排，`rotating` 宏包的 sidewaysfigure）是二阶推导、精确解和订正，44 个节点，所依赖的第一部分节点画成虚线框。字号约为原来的两倍。正文两处引用和传递约化的说明相应改写。`figcode/lim_fig_fullgraph.py` 改为生成两页图，标签移到 `lim_fig_fullgraph_labels.py`，旧的单页图删去。42 节点图保留。中文版同步。两版 28 页，无 Overfull，无未定义引用。

### 形式化边界短文：3.1 重写，画出全部 97 个节点的依赖图

- 3.1 开头点明：整篇论文的"验证"不是定义清楚的任务，能验证的是每一步和每个依赖关系，所以第一步是把论文拆成结论、记录依赖，后面的检查都挂在节点或边上。
- 写清切分：节点的三个条件（能判真假、在论文中有位置、只有一种证据）和四条规则（证据不同就拆，以诱导偶极为例；Lean 证明的代数引理单独成节点、物理结论不继承其状态；定义、约定、假设也成节点；汇总节点只组合上游）。
- 节点的两个标签：内容种类（八类）与证据状态（六种，表 2、图 3 计数），内容决定可能的证据，状态记录实际得到的证据。
- 边：97 个节点、183 条边，最长链 16 步，一阶方程距场方程 15 步，RN 背景展开被 11 个节点直接依赖、主关系 8 个。验证既查节点也查边：下游 Lean 定理的陈述包含上游结果时边被机械检查，其余边靠对照论文审阅节点陈述及其依赖。
- 新增整页图"完整依赖图"（`figcode/lim_fig_fullgraph.py` 生成 `figures/lim_full_graph.pdf`，传递约化后 132 条边，粗边框标出四条主要结论的终点节点）。
- 构建过程（逐节阅读、从主要结论往回追，各部分节点数，每个节点记录七项，式子到节点对照表）和演变（拆分节点、状态提升、第七种状态"只有我们的程序算过"最终清零）。原"inventory"一段并入。
- 一阶方程上游 42 个节点的图保留。中文版同步。两版 27 页，无 Overfull，无未定义引用。

## 2026-12-12

### 形式化边界短文：2.4 改为从四条结论逆向推出四个问题，答案移到第 3 节

- 2.4 重写：先说目标是验证 2.3 的四条结论，再以式 (1) 为例从结论往回推（结论是否从输入推出、输入是否算对、前提是否适用、写进证明器的是否是论文所说），"综上"得到四个问题。问题按逆向推理重排为：推理、输入、前提、形式陈述。每个问题只说明为什么要单独问，不说由谁回答。2.3 末尾 "For this paper only the logical structure matters" 一段并入 2.4 首段后删去。
- 原 2.4 的答案移到第 3 节：第 3 节开头新增一段概括哪种证据回答哪个问题，图 2 随之移来，行按新顺序重排并重新生成。"Lean 状态只表示第一个问题已回答"一句移到 3.1 定义状态处。第 3.3 节和附录 C 中原指"第一个问题"（形式陈述）的两处改为"第四个问题"。
- 中文版同步。英文 26 页、中文 25 页，无 Overfull，无未定义引用。

### 形式化边界短文：2.3 第四条写出精确解检验的主要结论

- 先说明 Alekseev–Belinski 解是不含近似的精确解，按小黑洞尺寸展开得到不依赖近区方法的检验，比值 $B$ 不依赖坐标和切分。一阶：正则场规则给出 $B_1$，是对一阶结果的独立确认。二阶：结果依赖奇异场的定义，最简单的定义在两源都极端时不通过，适配的定义通过但非极端时有剩余，因此精确解排除了错误定义却挑不出一般背景的二阶奇异场。中文版同步。两版 25 页，无 Overfull。

### 形式化边界短文：2.3 前三条结论写清楚

- 第 1 条标签改为 "First-order motion of the small black hole"，主语改为 the small black hole。第 2 条解释什么是诱导偶极（均匀外场中物体被极化，如导体球获得电偶极，偶极在二阶上带来额外的力），再说论文证明带电黑洞在均匀电场或磁场中按所需加速度运动时没有诱导偶极。第 3 条标签改为 "Second-order motion of the small black hole"，点明这是引力和电磁耦合时带电小黑洞的第一个二阶运动方程，在 Fermi 坐标中显式写出，并且正是 Lean 检验的对象。不用 "to our knowledge" 一类措辞。第 4 条待讨论。中文版同步。两版 25 页，无 Overfull。

### 形式化边界短文：2.3 四条结论改为编号列表

- 按方案三：四条主要结论写成编号列表，每条以斜体短标签开头（First-order motion、No induced dipole、Second-order motion、Exact-solution test），式 (1) 放在第 1 条内，对各项的解释移到列表之后单独成段。这是全文唯一的列表，其余仍为段落。中文版同步（标签为"一阶运动""没有诱导偶极""二阶运动""精确解检验"）。两版 25 页，无 Overfull，pdflatex 也通过。

### 形式化边界短文：2.3 首句点明并引用案例论文

- "The paper reaches four main conclusions." 改为 "The case-study paper [ZhangMotion] reaches four main conclusions."，中文"案例论文 [ZhangMotion] 得到四条主要结论。"两版重新编译，无 Overfull。

### 形式化边界短文：主论文引用改为 dongxiv

- `ZhangMotion` 原为 "Companion manuscript"，改为 dongxiv:2612.0001，附网址 https://dongxiv.org/abs/2612.0001/。标题与 dongxiv 上一致。中英两版重新编译，均无 Overfull、无未定义引用。

### 形式化边界短文：2.2 加物理图像，主要结论单列 2.3

- 2.2 借用主论文图 1（复制为 `figures/lim_setup.pdf`）作为新的图 1：大带电黑洞背景、小带电黑洞在引力加 Lorentz 力和自力下旋近、辐射引力波和电磁波，插图为近区。图中有 λ，图注交代 λ 是解族参数、物体质量和电荷为 λM、λq、近区按 1/λ 放大后是质量 M 电荷 q 的 RN 黑洞，并注明取自主论文。方法段补"labeled by a parameter λ … as λ→0 (Fig. 1)"。
- 2.2 拆成两个小节：2.2 The physics problem（自力、带电情形、奇异与正则场、此前的假设、方法），2.3 Main results of the case study（四条主要结论与式 (1)）。原 2.3 顺延为 2.4。其余图号自动顺延。
- 中文版同步（"案例论文的主要结论"）。英文 25 页、中文 24 页，无 Overfull，无未定义引用。

### 形式化边界短文：2.2 明确列出原论文的四条主要结论

- 2.2 第三段拆成两段：方法一段不变，新增一段明确写出原论文的四条主要结论（一阶正则场中的 Lorentz 力且近区无局部力、诱导偶极为零、二阶保持检验体形式并写出显式方程及其在电真空中依赖的归属规则、Alekseev–Belinski 检验）。一阶运动方程作为显示公式 (1) 写出，逐类说明各项（线性化 Lorentz 力、电磁自力、引力自力、耦合项 $-\tfrac12qh^{\rm R}_{00}E_i$）。精确解检验给出比值 $B=1+B_1\varepsilon+B_2\varepsilon^2+\cdots$。依赖图的终点即这四条结论，第 3.1 节将从这里往回拆分。
- 中文版同步。两版 24 页，无 Overfull，无未定义引用。

## 2026-12-11

### 形式化边界短文：第 3 节并入第 2 节，图 1 放大，2.3 的例子改白话

- 原第 3 节 "What is being verified?" 很短，属于概念框架，改为第 2 节的 2.3 "What verification can mean"（中文"验证可以指什么"），内容不动，后续各节编号减一，结构段相应合并成一句。
- 2.3 第一个问题的例子原写 "an identity for the coefficient of $\lambda^2$ in a truncated algebra"，λ 此处未定义，外行也看不懂。改为白话：二阶运动方程在 Lean 里变成两个代数表达式之间的恒等式，Lean 证明了它，但这两个表达式是否就是论文的方程要靠对照论文判断。λ 改在第 3.3 节截断代数处首次定义（"the parameter of the family, proportional to the size and mass of the body"）。
- 图 1：作图脚本中字号 9.5→11.5、图例 9→11、点略大，插图宽度 0.86→1 倍版心。只重新生成了这一张图。
- 中文版同步。英文 24 页、中文 23 页，无 Overfull，无未定义引用。

### 形式化边界短文：第 2 节背景重写，结构段补全，统一叫 Physlib

- 2.1 拆成四段：Lean 是什么（原文）、Mathlib 及我们用到的部分（精确有理数、有限维向量矩阵、多项式恒等式策略、一处渐近记号，不用微分几何）、为什么直接建在 Mathlib 上而不用 Physlib（缺弯曲时空 Maxwell、电磁能动张量、Einstein–Maxwell 方程组和微扰展开，且我们的定理是一点处的有限代数）、两个特点（原文）。修掉了 "Appendix C ... It covers algebra" 的指代错位。
- 2.2 重写给不读原论文的读者：自力是什么、为什么重要（极端质量比旋近的引力波波形）；带电情形的耦合、自身场在物体处发散需切成奇异和正则部分、此前把"只受正则部分推动"当前提；原论文如何用 Gralla–Wald 解族、远区近区匹配、可解条件即运动方程推出它，推进到二阶并用 Alekseev–Belinski 解检验。最后一段（逻辑结构）不动。
- 引言结构段改为 "The paper is organized as follows."开头，补第 10 节结论和附录 A、B、C 各一句（按 BH 论文逐个点名附录的格式）。
- PhysLean 统一改称 Physlib：附录 C 标题和小标题、第 8 节，首次出现处交代前身。附录 C 末尾与 2.1 重复的两句删去，改为指向第 2 节。英文版加 `xurl` 使附录 C 的网址可断行（中文版已有）。
- 中文版同步。英文 24 页（多约半页），中文 23 页，均无 Overfull，无未定义引用，pdflatex 也通过。

### 形式化边界短文：第一条结论说清分界线

- "First, the dividing line is not between mathematics and physics." 没说清分的是什么、真正的线在哪里。改为先说明是"证明器检验了与没检验的部分之间的分界线"，给出两个方向的例子，再说"The line runs between finite algebra and analysis"，最后说明数学与物理之间的线只涉及定义、建模假设和物理解释这少数结论。中文版同步。两版 23 页，无 Overfull。

### 形式化边界短文：第二条线改写为"目标、进展、缺口"

- 第二条线原来罗列细节，没说清目标和差距。改为一段：目标（"物理的 Mathlib"，机器检验、可复用、给 AI 做物理推理的环境），进展（Physlib 在物理本身就是代数的地方，指标记号、反常相消、量子 Stein 引理，以及双 Higgs 二重态势稳定性中发现文献错误），三道缺口（数学还没有、许多物理结果没有严格证明、定义是否刻画物理无法由形式证明确定），其他项目各补哪部分（量纲类型、Douglas 的命名前提），最后点明第一道是时间问题、第二道是未完成的数学、第三道无论多少努力都存在。吸附理论只留在表 1。中文版同步，均为一段。两版 23 页，无 Overfull，无未定义引用。

### 形式化边界短文：Physlib 一句拆开并补引用

- 第二条线首句拆成三句：改名与合并、内容范围、一个研究级成果。Physlib 后加引用（Krippendorf 等 2026 观点文章和 Physlib GitHub 仓库），"tensor index notation" 后引 Tooby-Smith 2024（arXiv:2411.07667），新增一句"在其中形式化双 Higgs 二重态势的稳定性条件时，发现了文献中的一个错误"，引 Tooby-Smith 2026（arXiv:2603.08139）。两篇新文献经 arXiv 元数据核对，后者摘要确认发现 2006 年一篇常被引论文的论证错误。中文版同步。两版 23 页，无 Overfull，无未定义引用。

### 形式化边界短文：明确第一条工作线

- 第一条线那段原以 "Most of this work uses Lean 4 ..." 开头，没有交代共有三条线，也没点明第一条，后文却出现 "A second line"。段首加 "Work bearing on this question falls into three lines. The first formalizes mathematics and physics directly in general-purpose proof assistants."，原句改为 "Most of it uses ..."。中文版同步。两版 23 页，无 Overfull。

### 形式化边界短文：缺口写成举例

- 引言第一条线末句 "Field equations on a Lorentzian manifold and the analysis of their solutions are not yet available." 改为 "Much of what such a calculation needs is not yet available, such as field equations on a Lorentzian manifold and the theory of hyperbolic partial differential equations that governs their solutions."，表明只是举例。中文版同步。两版 23 页，无 Overfull。

### 形式化边界短文：Isabelle 例子后加 "and so on"

- 引言第一条线中 Isabelle/HOL 的三个例子之后加 "and so on"，中文版加"等等"，表明不止这三个。两版 23 页，无 Overfull。

### 形式化边界短文：引言第二段的 AI 例子

- 加 "For example"，表明球堆积和 IMO 只是举例。"AI systems that write Lean proofs perform at the level of olympiad medalists" 写具体为 "AI systems have written Lean proofs, checked by the Lean kernel, for problems of the International Mathematical Olympiad at the level of medalists"（AlphaProof、Aristotle）。中文版同步。两版 23 页，无 Overfull。

### 形式化边界短文：引言第二段第二句

- "Long calculations in physics contain algebraic errors, and published coefficients are sometimes wrong." 容易被读成暗指他人，改为 "Long calculations in physics can contain errors that are hard to catch by checking them by hand."，中文版"物理中的长计算可能含有错误，而这些错误很难靠个人验算发现。"两版 23 页，无 Overfull。

### 形式化边界短文：引言第一段末句和第二段首句

- 第一段已不提黑洞，末句 "... does not by itself show that a black hole moves in a particular way" 改为 "A verified identity between mathematical expressions does not by itself show that the body moves in that way."，接前一句的 "how a body moves"。
- 第二段首句 "This does not make formalization decorative." 指代不清且语气防守，改为正面的 "Formal verification nevertheless matters for physics."，后文不动。
- 中文版同步（"数学表达式之间的一条恒等式被验证了，本身并不说明这个物体就这样运动。""形式验证对物理仍然重要。"）。两版 23 页，无 Overfull。

### 形式化边界短文：引言第一段一句改写

- "The paper claims something about a physical system, and the route ..." 意思太虚，改为 "Such a paper makes claims about a physical system, such as how a body moves, not about mathematical objects. Before such a claim can be stated formally, one has to choose a model, an approximation scheme, and conventions, and to import results from other work." 中文版同步。两版 23 页，无 Overfull。

### 形式化边界短文：引言调整顺序，案例和结论移到表 1 之后

- 删去原第 2 段（点名本文案例、97 个结论、三条结论），第 1 段末尾改为一句不点名的预告："We address this question through one complete research derivation, and the answer is that it can be verified in part, and that the part can be located precisely."
- 表 1 之后的长段拆成三段：表格与空白、案例（新写：带电黑洞论文从 Einstein–Maxwell 场方程推出一阶方程、推进到二阶、用 Alekseev–Belinski 解检验，再说明拆成 97 个结论和各类证据，数字只在这里出现一次）、结论与新意（原第 2 段的三条结论，接原有的三点新意和与 Douglas 的区别）。前五段只有提问和综述。
- 中文版同步。两版均 23 页，无 Overfull，无未定义引用，不用分号。

### 形式化边界短文：引言第一段删去对本文案例的提前点名

- 删去 "here the motion of a small black hole~\cite{Barack2019}"，中文版同步删去"这里是小黑洞的运动"。Barack–Pound 2019 在第 2.2 节仍被引用。两版均重新编译，23 页，无 Overfull。

## 2026-12-10

### 形式化边界短文：新增中文版

- 新增 `papers/formalization_limits/lean_formalization_limits_cn.tex` 与 PDF，与英文版逐节对应：标题"物理推导能被形式化验证吗？以带电小黑洞为例"，摘要、正文十节、附录 A–C、五张表全部译出，图沿用英文版。xelatex（ctexart）编译，导言区的表格间距与浮动参数和英文版相同，另加 `xurl` 让网址可断行。23 页，各表所在页与英文版一致，无 Overfull，无未定义引用。全文不用分号。
- 中文版沿用英文版当前的文字，包括引言里先给结论的段落顺序、附录 C 用 PhysLean 的叫法和"尚未公开，可向作者索取"的数据说明。英文版以后改动时同步改中文版。

### 形式化边界短文：表 1 去掉"数学"一行

- 表 1 只讲物理，删去"Mathematics"一行，成为 3×3。原在该行的数学形式化文献在引言正文里仍有引用。表注补一句说明 "Textbook physics" 指已确立的理论和标准结果（狭义相对论、平直时空电磁学、均匀宇宙的宇宙学）以及教科书和竞赛题，区别于当前研究的结果。正文引出表格的句子相应去掉 "mathematics or"。23 页，无 Overfull。

### 形式化边界短文：所有表格统一加大间距

- 行间距仍嫌紧：`\arraystretch` 对多行格子作用很小，改把 `\extrarowheight` 从 1pt 加到 6pt，每行上方统一多出一段固定间隔。表格变高后表 3、表 4 被推到文末，全局调浮动参数（`topfraction` 0.9、`textfraction` 0.08、`floatpagefraction` 0.7），各表回到首次引用附近。23 页，无 Overfull。
- 导言区加 `caption` 包，`\captionsetup[table]{position=top,skip=8pt}`，表题与表格之间留出间隔。全局 `\arraystretch` 设为 1.35、`\extrarowheight` 设为 1pt，行间距加大，对全文 5 张表都生效。表 1 里原来单独设的 `\arraystretch` 删掉，改由全局设置控制。xelatex 与 pdflatex 均通过，23 页，无 Overfull。

### 形式化边界短文：引言加表 1（形式化工作与本文）

- 在引言综述三条线之后、"What is missing" 段之前加 4×3 表 `tab:landscape`：行为数学、教科书物理、单个研究结果、含新结果的完整研究推导，列为"写成定义并在证明器里证明""物理输入写成公理或命名前提""逐结论记录最强证据并比较不同检查"。引言引过的形式化工作都填进相应格子，本文在右下角。"What is missing" 段前加两句引出表格。其余段落、第 2.1 节、第 8 节和附录 C 未动。
- 浮动位置用 `[!tbp]`，表在第 4 页。xelatex 与 pdflatex 均通过，23 页，无 Overfull，无未定义引用。

### 形式化边界短文：引言第一段补引用

- 第一段原来没有引用，按讨论加 6 处：证明助手检查什么（Avigad–Harrison 2014）、数学形式化成功的含义（Gonthier 2008 四色定理、Hales 等 2017 Kepler 猜想）、物理与数学严格性的差别（Jaffe–Quinn 1993）、小黑洞运动的近似方案（Barack–Pound 2019）、从物理系统到形式陈述要经过模型（Frigg–Hartmann，斯坦福哲学百科 "Models in Science"，2025 修订）。新增 4 条均经 Crossref、AMS 或 SEP 原页核对。xelatex 与 pdflatex 均通过，22 页（参考文献多出一页），无 Overfull，无未定义引用。

### 形式化边界短文：引言重写为小综述

- 引言从六段改为八段，按讨论定的结构：标题的问句、先亮三条结论、为什么是现在（AI 让形式化规模变化、AI 参与物理推导）、底座与缺口（Lean/Mathlib、Isabelle 中的相对论和 ODE、Lorentz 流形上的场方程仍缺）、物理层（Physlib 及其量子信息部分、量纲类型、Douglas 的命名前提，以及它们解决不了模型与物理系统是否相符）、AI 自动形式化物理（LeanPhysBench、PhysProver、FormalPhysics 的语义漂移、专家审查案例、Krippendorf 等的观点文章）、空白与本文的三点新意（覆盖全部节点的证据记录、62 个非 Lean 节点按障碍分类计数、同一推导上形式证明与独立重算的比较），并说明与 Douglas 的差别。路线图段不变。第 2.1 节未动。
- 新引 13 篇，每篇都用 arXiv 元数据核对过作者、年份和摘要中引用的数字（LeanPhysBench 16% 与 35%）：Hariharan 等 2026、Hubert 等 2025（AlphaProof，Nature）、Achim 等 2025（Aristotle）、Krippendorf–Sarra–Tooby-Smith 2026、Schmoetten 等 2022、Chow 等 2026、Meiburg 等 2025、Foster–Wolff 2023、Bobbin 等 2025 与 2022、Li 等 2025（Lean4PHYS，注意其 "PhysLib" 与社区 Physlib 不是同一项目，文中未混用）、Zhang 等 2026（PhysProver）、Ilin–Nugent 2026。
- xelatex 与 pdflatex 均编译通过，21 页（原 20 页），无 Overfull，无未定义引用。

### 形式化边界短文：改标题

- 原标题 "What a Lean Formalization Establishes About a Physics Derivation: Lessons from the Motion of a Small Charged Black Hole" 太长，排版时 "Hole" 单独落在第三行。改为问句："Can Physics Derivations Be Formally Verified? / The Case of a Small Charged Black Hole"，两行，默认 `\LARGE`。问句不对某个工具的能力下断言，副标题表明答案来自一个完整做下来的案例。`figcode/README.md` 里的标题同步改。xelatex 编译，20 页，无 Overfull。

### docs/ 按主题整理

- 原来 24 个文件平铺在 `docs/` 一层，改为一个主题一个文件夹：`docs/charged_bh_motion/`（问题、路线图、文献核查、归档，`verification/` 放验证总览，`verification/blind/` 放五次独立重算的规格、报告和数据包）和 `docs/numerics/`（第二篇的计划书 `proposal-numerics.md`，首次提交）。都用 `git mv`，历史不断。
- `docs/README.md` 重写为全部文档的索引，包括 docs 以外的论文、程序、Lean、视频的位置。根目录 README 加一行指向它。
- 全仓库引用旧路径的地方同步改掉：README、CHANGELOG、`derivations/p1/` 的说明和导出脚本、`lean/` 的说明和生成脚本、`Statement.lean` 注释、作图与标记版脚本（`fig_verif_chain.py`、`mark_paper.py`）、视频代码，以及 docs 内文件之间的相对链接。检查过全部相对链接，没有断的。
- 路径变长后 `Statement.lean` 第 24 行注释超过 100 字符，Lean linter 报警告，GitHub Actions 的 `check.sh`（不许有警告）失败。把两行注释折行，本地 `check.sh` 全部通过（94 条定理）。

## 2026-12-09

### 形式化边界短文：新增附录 C "Lean and PhysLean for physicists"

- 给没用过证明助手的物理读者：以零阶 Lorentz 力的定理 `L6` 为例讲一条 Lean 定理怎么读、证明做了什么、哪些问题 Lean 回答不了；我们用到的 Mathlib 部分（有理数运算、有限维向量与矩阵、`ring`/`linear_combination`、一处渐近记号），以及 Mathlib 缺洛伦兹流形上的场方程；PhysLean（现为 Physlib）截至 2026 年 12 月的内容（洛伦兹群、带类型的张量指标、单位与量纲、标准模型结构、Wick 收缩；实验区已有坐标图上的度规场、曲率与真空 Einstein 方程，尚无弯曲时空的 Maxwell 方程和 Einstein–Maxwell 耦合），以及我们为什么直接建在 Mathlib 上；入门链接与本仓库的检查命令。内容逐项对照 Physlib 仓库核实。
- 第 2.1 节加一句指向附录 C。pdflatex 分支补 `↔` 的字符映射。xelatex 与 pdflatex 均编译通过，20 页，无 Overfull。

### 形式化边界短文：第 6 节补 PhysLean

- `papers/formalization_limits/lean_formalization_limits_en.tex` 第 6 节 "Physics and mathematics" 在三条差别之后补一段：PhysLean 走的是“先把物理对象写成数学定义，再证明”的路线，能缩小第二、第三条差别（数学工具和计算的证书检查），但消除不了第一条（从物理系统到数学模型那一步不在任何形式系统之内）。编译 19 页，无错误、无未定义引用、无 Overfull。

## 2026-12-08

### `papers/` 按文章分文件夹

- 主论文移到 `papers/charged_bh_motion/`（中英文稿、`refs.bib`、`latexmkrc`、自己的 `figures/`、`figcode/`、`drafts/`），形式化边界短文移到 `papers/formalization_limits/`（稿件、`lean_limits.bib`、6 张 `lim_*` 图及其脚本，另配一份 `latexmkrc` 和图脚本说明）。两篇的图与文献库没有交叉。全部用 `git mv`，历史可追溯。
- 随之更新：README、`docs/` 各文档、`derivations/p1/calc.tex` 中的路径，`fig_mp_check.py` 引用计算程序的相对路径，标记版脚本读主表的路径，依赖图生成脚本读 `.aux` 的路径。主表与依赖图重新生成，只有路径变化。CHANGELOG 中描述已不存在文件的历史条目保留原样。
- 三篇在新位置编译：中文 63 页、英文 66 页、短文 19 页，均无错误、无未定义引用、无 Overfull。英文 PDF 是 12 月 8 日的版本，与 dongxiv:2612.0001v1 正文一致。

### 英文版发布于 dongxiv

- 英文版发布为 dongxiv:2612.0001v1（<https://dongxiv.org/abs/2612.0001>），分类 General Relativity and Quantum Cosmology，交叉 Classical Physics。Formal proof 一栏：Lean 4 + Mathlib，the algebraic steps of the derivation (94 formal statements)，源码指向本仓库 `lean/`。发布的 PDF 与本仓库 `papers/charged_bh_motion/paper_en.pdf` 文字一致。
- 发布时 dongxiv 后台只识别出 1 个图（矢量图里的文字标注和图注接在同一行），已在 dongxiv 仓库修正识别规则。页面上 Comments 改为 5 figures、摘要里的 near-zone 补回连字符。
- 尚欠：本仓库已公开，但附录 D 末句和附录 E 末句仍写代码“可向作者索取”，需改为公开地址，再发 v2。

## 2026-12-07

### 式 (24)、(25) 加 label，挂到节点 `null`

- 左零空间的基 $w_1,\dots,w_4$（式 (24)、(25)）原有式号但无 label，主表挂不上，标记版里空着。中英两版各加 `eq:wnull1`、`eq:wnull2`，全部式号不变（编译前后逐条比对）。节点 `null` 的陈述改为“可解条件见式 (22)、(23)，……基见式 (24)、(25)”，主表与依赖图重新生成，只有这一行变化。标记版里这两式现标“Lean 已证”。

### 英文通读与结论措辞

- 英文全文通读的语法修订：bookkeeping、多余的 therefore、quadratically、附录 B.2 公式后的分号改句号、Abraham–Lorentz–Dirac 统一，中文对应处同步。表 1 英文单元格里的三个分号改为句号，与中文表一致。复查：两版 73 个式号逐个一致，主表中式号与 label 的对应无误。
- 结论第一段：一阶的空缺改由本文自己陈述（“都以假设为起点，还没有从场方程出发的推导”），不再写成回应 LFW 提出的问题（作者修改，中英同步）。

## 2026-12-05

### 中文版按英文逐段对照修订

- 英文不动，中文按英文改正约 45 处意思出入：补回漏掉的限定（无自旋、取自旋为零之前、在近区方法内、静态等），删去英文没有的主张（“第一次”“唯一的”“全部”等），改正交叉引用与引言路线图。

### 目录 `paper/` 改名为 `papers/`

- `git mv paper papers`，README、docs、CHANGELOG、`derivations/p1` 中的路径同步改为 `papers/`，依赖图生成脚本的路径一并更新后重新生成主表（页码随近期修改更新）。两版论文在新目录下编译通过，无未定义引用。
- 同期在本地生成了带验证状态标记的中英文版 `papers/charged_bh_motion/paper_cn_marked.tex`、`papers/charged_bh_motion/paper_en_marked.tex`（脚本 `papers/charged_bh_motion/figcode/mark_paper.py`，按主表“节点与论文的对应”在页边标出第 2–6 章各式、各段的状态），未入库。

## 2026-12-03 至 12-04

### 逐章审阅（作者审阅，Codex 复核）

- §2：Maxwell 方程那句的指代、$M$ 与 $q$ 称为零阶近区解的参数（加 (H) 之前不预设黑洞）、记号表说明 §5.1 和附录 A、B 省略横线、图 2 图注加“在 (H) 下取 $\bar a=0$”、§2.2 的 $\lambda M$、$\lambda q$ 限定为领先阶。
- §3：宇称论证用场方程分量代替未定义的 $Q$、常数部分写作 $c_{\alpha\beta}$ 连同其 RN 响应、矩阵分块按数据列与未知列称呼、纯规范扰动落在 $(\mathsf A|\mathsf U)$ 的右零空间、二次远区数据不进入运动块的理由改为反射与时间反演、§3.5 补单极修正只平移 $M$ 与 $q$。
- §4.8：与 FHI 比较时，$qM\dot{\boldsymbol E}$ 的系数写成“在质量偶极为零的条件下确定”，两种处理是否一致留待逐项对照。
- §6：AB 平衡条件定义 $m_i$、$e_i$ 和下标、$e_2<m_2$ 的取值只作代数检验、由红移反求半径取与 $R=\ell+m_2$ 连续相接的根、MP 中质量修正的反证改用“视界面积与位置无关”（§6.3、附录 B.5、结论三处）。
- 结论删去一处重复的句子。表 2 行距加大、各列左对齐，与表 1 一致。

## 2026-11-27

### 假设排成缩进的陈述块（经作者审查）

- 新环境 `assumptionblock`（左右缩进 1.5em，上下等距）：§2.3 的 (i)–(iii) 一块，§2.5 的 (H) 一块，替代原来上方留大空、下方无空的 `\paragraph`。(H) 首次出现时说明 “labeled (H) for horizon”。中英两版同步。
- 同期按 Codex 意见：表 1 中 MST 1997 归入匹配渐近展开一栏，电磁一行改为“不含物体自身的引力”，表注写明二阶电真空结论的条件；一阶首次主张写明“包含引力自力、电磁自力及其耦合”；引言各节安排不再列附录（作者修改），一阶主张去掉 to our knowledge（作者修改）。

### 引言重排、新增表 1、图 1 改为三维（经作者审查）

- 引言按“空白 → 问题 → 解决与新意 → 方法 → 各节安排”重排（中英两版）：空白段不再宣布结果；“Our question is” 一次提出一阶与二阶两个问题和对与切分无关检验的需要；随后 “In this paper, we address both questions” 给出一阶、二阶的原创性和精确解检验；方法三段以 “Neither question can be answered with a point-particle model alone” 开头。一阶保留作者写的 “To our knowledge, this paper gives the first derivation…”，二阶为 “This is also, to our knowledge, the first derivation…”。
- 新增表 1（`tab:literature`）：行为只有引力、只有电磁、耦合，列为一阶处方或重正化、一阶场方程推导、二阶场方程推导，“本文”加粗；Gralla 2010/2013、FHI 2008 与各静态检验写在表注；行距 1.25 倍加行后留白，行间不画横线。
- 图 1 改为三维视角（倾斜轨道平面、透视网格、有明暗的球、图上标注加底部图例，线型与图一致），脚本 `papers/charged_bh_motion/figcode/fig_setup.py`。表号、图号顺延，依赖图重新生成。

### 新增图 1：物理图像（经作者审查）

- 先出两个候选（三维弯曲面、二维场与力）给作者审查，作者选二维版并经两轮修改后同意入文。
- 图 1（`papers/charged_bh_motion/figures/setup.pdf`，脚本 `papers/charged_bh_motion/figcode/fig_setup.py`）：两个同号电荷叠加场的数值积分场线、渐淡的内旋世界线、双臂螺旋引力波前与单臂螺旋电磁波前（透明度按 $1/r$）、检验体力与自力箭头、近区插图（RN 黑洞在均匀场 $\boldsymbol E$ 中、加速度 $\boldsymbol a$，方向与小黑洞所在处一致）、图例。放在引言“最自然的例子”一段，中英两版共用，原图 1–4 顺延为图 2–5。依赖图按新页码重新生成。

### 自旋解用 $J$ 写出（Codex 最终意见）

- §5.1 与附录 B.2：自旋模式改写为 $w=qJ/(Mr)$、$h_0=-2J/r+q^2J/(Mr^2)$，不再含 $1/q$，$q=0$ 时也有定义，与 Lean `S4spin'` 的参数化一致；$g=2$ 限定 $q\neq0$。SymPy 核对与原式等价。

### 长文终审（中英两版十处）

- 错误：§5.4 P 规范中二次项含 $Z^{(1)}$ 或 $h^{\rm H}(\gamma)$（原写“速度”）。
- 说过头或歧义：摘要“近区不产生局部力”限定在这一阶；结论 “establish” 改为 “support”，并除去非极端剩余量；§7 “Hence” 改为“结合交叉项的计算”；§6.1 写明展开时固定 $\ell$、$m_2$、$e_2$、$e$，$R$ 值是 $\varepsilon=0$ 时的值；§6.3 $q^4/6$ 补“外场幅度取 1”；附录 A 度规未知列的贡献在 $1/r^3$、$t/r^4$ 阶（原写 below）。
- 记号：一阶远区场 $r^2$ 系数改为 $\tilde h_B$、$\tilde h_C$、$\tilde a_B$、$\tilde a_C$，与 (ck15) 的 $\dot h_C$ 区分，(ck15) 的 $\boldsymbol a_2$ 用粗体；§5.6 $\mathcal L_\xi h^{\rm H}$（原 $h^{\rm R}$）。

### 短文终审

- 自动检查：pdflatex、xelatex 均通过，19 页，无 Overfull、缺字、未定义引用，bib 与引用一一对应，正文无分号。
- 通读后订正五处：引言与图 6（图注和图中文字）同 §7 的修订对齐（定义、假设、解释可写进 Lean，形式证明裁决不了的是它们与物理系统是否相符），图注“只受工程量限制”改为“主要受”；§4.1 指代改为 “The analytic statement”；§4.2 写明第四、五次的比对由项目中的 AI 助手完成；§4.3 写明 `hier_unique` 是四种手法之外的例外。

### 短文按 Codex 意见修订

- 偶极节点：写明 Lean 已证的是磁型三解、$H_0=r$ 与降阶第二解、$I_1$，不含 $I_2$、$I_3$ 各自的方程组。
- 图 2 图注：入边是论证依赖，不是 Lean 陈述的假设（矩阵以定义形式内含于定理）；蓝色为独立重算或核对（`Sr0` 为从 ZP 通式的独立提取）。
- 18 个“定义、假设、汇总”节点改为“形式证明单独无法裁决的部分”，说明它们本身可写进 Lean。摘要、引言、结论中“有限代数已检查”限定为建立在大计算之上的代数，大计算本身由独立重算检验。
- 盲算的认知偏向改为风险，共同规格带来的错误保留为已发生的事实。
- HepLean 改为“后更名 PhysLean，现已与量子信息库合并为 Physlib”（已网上核实）。
- 图 2 改为紧凑排版、整页宽，节点字号放大，页宽下可读。标题保持作者最新给定的版本，未按 Codex 建议恢复旧标题。

### 短文可用 pdflatex 编译

- `lean_formalization_limits_en.tex` 用 `iftex` 区分引擎：pdflatex 下把 Lean 代码中的 11 个 Unicode 字符映射为数学符号，xelatex 下用 Menlo。`latexmk -pdf`、`latexmk -xelatex`、`latexmk` 均通过，无 Overfull。

### 形式化边界短文改写（`papers/formalization_limits/lean_formalization_limits_en.tex`）

- 在 Codex 初稿基础上重写为完整短文（18 页）：背景（Lean、物理问题）、四个“验证”问题、方法（依赖图、五次重算、Lean 的四种手法与三段真实 Lean 陈述、公理检查与 CI）、三条路径、检查发现的错误（表 2，含发现者与性质）、62 个非 Lean 节点的障碍分类（表 3，每类附例）、物理与数学的差别、报告建议、附录（五次重算、Lean 开发）。
- 六幅图：四个问题 × 证据（`lim_questions`）、一阶方程上游 42 节点依赖图（`lim_eom1_graph`）、状态与障碍计数（`lim_counts`）、条件定理流水线（`lim_pipeline`）、截断代数示意（`lim_jets`）、三层结构（`lim_layers`）。脚本 `papers/formalization_limits/figcode/lim_fig_graph.py`、`lim_fig_schematics.py`，数据 `lim_nodes.json`。
- 参考文献 `papers/formalization_limits/lean_limits.bib`（19 条，逐条核实），xelatex 编译，无 Overfull，无分号。审阅时订正：电真空的两条前提（归属规则本身与其推广）、epistemically blind、ACL 出处、解族存在性改为“作为假设，耦合理论中就我们所知未证明”。

### Codex 终审两处

- §5.1：$\alpha=0$ 对 $|q|\le M$ 成立（原写 $q\le M$，带符号电荷下范围过宽）。
- §6.3 与附录 B.5、D.2（中文）：非球对称时称“Misner–Sharp 型的量 $\tfrac r2(1-g^{rr})$”，不称 Misner–Sharp 质量。
- Codex 其余核对（近期公式、去分号、主张范围、中英对应、附录 D 计数、参考文献）无问题。

### 终审：精确解检验的表述统一（中英两版）

- 自动检查通过：无 Overfull、无未定义引用，中英式号表号一致，引用与 bib 一致，中文无分号，附录 D 计数一致。
- 摘要拆开一处歧义句（真空与一般电真空分两句）。
- 引言（两处）、§5 末、结论（两处）不再把整组精确解检验说成与切分无关，统一为：精确解给出与切分无关的不变量，同一精确解检验正则场规则（与上一轮对摘要的限定一致）。

### 按 Codex 审查限定四处说法（中英两版）

- 摘要与结论：一般电真空中排除的是静态均匀背景电场、磁场和加速度与物体自身场的交叉耦合，含时间导数的交叉项由阶次判断（与表 3 一致）。
- §6.3：准局部质量取大距离展开的常数项，Misner--Sharp 质量按坐标角度平均，按面积加权则差 $q^4/6$（附录 B.5）。
- 中文引言：改为“在一阶上得到由该正则场驱动的运动方程”。
- 引言与图 4 图注：Lean 检验的是附录 D 列出的代数步骤。

### 中文版去掉全部分号

- `paper_cn.tex` 224 处“；”改为句号（188）、逗号（30）、顿号（2）或“一是……二是……”（两处列举），引用、式子、标签不变。小节标题与英文一致改为冒号。

### 附录逐项自查

- 附录 A 用 SymPy 独立重算（`derivations/p1/code/appcheck_A_*.py`）：恒等式 (65)–(69)，四个数据列的 $\mathcal R_{1a}$、$\mathcal R_{1b}$（表 5 逐格），各列 $R_{00}$、$R_{i0}$、$R_{ij}$，电磁应力，Maxwell 三部分与表 4，表 6 四个规范生成元，全部与文中一致。
- 附录 B：B.1 的 $w_1Q$、$w_2Q$，B.2 五个规范变换公式、部分分式与降阶（`appcheck_B2_gauge.py`），表 7 第二规范的视界正则性，均一致。B.3–B.5 的结果已由独立重算确认。
- 附录 C：表 8 五个值、两处纯规范算式、$a_{22}$ 两种方法，与附录 A 及第四次重算一致。
- 表述订正：B.2 磁型“剩下的一个解”（原为复数）；附录 C 写明 $D^E$、$D^F$ 对该生成元为零，中文同处去掉分号；B.5 的 $P(r)$、$R(r)$ 改为 $p(r)$、$s(r)$，避免与 P 规范和半径 $R$ 同名。

### 英文版去掉全部分号

- `paper_en.tex` 正文 192 处分号改为句号、逗号加连词、冒号或括号，含义、式子、引用不变（数学中的分号保留）。

### 全文通读后的订正（中英两版）

四个代理分段通读（重算矩阵、零空间、主关系、$g_{00}$ 三阶项、(45)–(48)、附录 A 各列、$B_1$/$B_2$/$\Delta'$、表 7，均无误），按核实后的清单修改。
- 错误：§6.2 静电势改为 $\Phi=-A\cdot\xi$（与第 2 节约定一致，数值不变）。§6 Bonnor 条件、$T$ 与 §6.4 中的 $e$ 改为 $e_1$，并写明 $R$ 由 $N$ 定出。附录 B.2 的 $q=0$ 极限改为 $A_t=+E(r-2M)\cos\theta$。§5.3 $Z^{(2)}=\tfrac12(\Xi+\xi\cdot\partial\xi)|_\gamma$。§5.6 $j^{\rm R}_{\rm G}$ 中 $j^{\rm P}\to j^{\rm S}$。§3.5 常数部分 $c_{0i}$ 的宇称为奇。附录 D：上游 42 个节点，删去“电真空还剩两个”，“三次重算”改为五次并写明第五次的方法。
- 说过头或不一致：摘要与结论不再说整组检验与切分无关（$B$ 是不变量，检验用从精确解取出的正则场）。结论引 `eq:Deltapfull`。`eq:Deltap` 写成 $(e_2^2-1)^2/5$。§6.2 数值例补 $e=1$、同一参数点、$r_{1,2}$ 定义。§3.5 量纲论证列全。§4、§5 措辞（规范协变、有理式、下两小节、三阶 $g_{00}$ 的 $-\tfrac23$ 部分）。附录 B.5 解释 $q^4/6$ 的两处出现。MP 检验中 $q=M$ 只是对近区系数取值。附录 D/E 措辞。
- 中英对齐：中文摘要补“据我们所知”“或在重正化假设下得到”“静态构型”“非极端时仍有剩余量”“静态检验体近似”、加速度；中文引言补二阶检验范围；中文 §5 结论补归属原则；其他零散几处。
- 记号：$\zeta\to\xi$（第 125 行），记号表后补多义记号（$f$、$\mu$、$\alpha$、$\chi$、$c$、$\varepsilon$、$X$、$h_B,h_C$、Gralla 的 $g,k$），$\gamma$ 的位置，$\boldsymbol b$、$h_B,h_C$、$Z^0$ 就地定义，加速度用粗体。
- 参考文献：删去三条未引用条目，页码统一为首页，PhysLean 注明原名 HepLean。
- 依赖图与图 4 重新生成。

### Lean 持续集成；内部报告终审

- 新增 `.github/workflows/lean.yml`（与 geometry-research 相同）：推送改动 `lean/` 时在 GitHub Actions 编译并运行 `lean/check.sh`。README 与 `lean/README.md` 加 Lean 徽章。本地 `check.sh` 全部通过（94 条定理）。
- 内部报告终审：摘要不再说“保证其余部分没有错误”，改为在覆盖范围内排除推理错误。区间算术工具的现状注明未核实。§6.4 区分 6.1（不能形式化）与 6.2（要等数学证明）。

### 内部报告按 Codex 审查订正六处事实

- `hier_unique` 含条件式渐近分析，摘要与 §1.2 不再把 Lean 工作全称为有限代数，`ABinv` 只进了代数部分，视界极限与面积关系是前提，§4.1 的逐元一致只属第一次重算，§4.7、§5 分别写明第四次（读过论文、含高精度数值）、第五次（`B2` 用 Python）、`Sr0`（以 ZP 系数为输入）的性质，§4.7、§6.5、§7.3 限定“可进 Lean”只指计算子命题，§7.1 限定为 94 条定理覆盖的步骤，摘要同步。

### docs/README.md

- 新增 docs 目录说明：先读哪几份、各文件用途、五次独立重算的规格与报告对照表。

### 内部报告：物理论文的形式化做到了什么、做不到什么

- 新增 `docs/charged_bh_motion/verification/verif_formalization_limits.md`（初稿）：分界线是“有限代数 / 分析 / 建模与解释”，而不是“数学 / 物理”。讲进 Lean 的四种手法（一点处的 jet、截断幂级数、证书、条件定理）与陈述忠实性的缝隙，62 个非 Lean 节点按障碍性质分九类（定义、建模、约定、未证明的数学、库中没有的已知数学、函数空间上的对称性、大规模有限代数、数值、无误差估计的近似、文献、汇总与解释），独立重算的作用与实例，数学与物理论文的差别，附逐节点分类表。

### 附录 D.3 缩短，D.5 更新

- D.3（Lean 中的检验）英文由约 2100 词缩为约 820 词，中文同比例：方法（一点处的数组表示、证书由计算机代数求出）在开头讲一次，六组各写一段，只写证明了什么、对应哪些式子，不再逐条列定理。各组末尾"留在文中"的前提移到 D.5。94 条与各组数目、式号引用保留。
- D.5：新增一段集中列出 Lean 定理在 Lean 外的前提。删去"仍只经我们程序计算的部分"（已无此类节点），"三次重算"改为"五次"。
- 页数：中文 62→61，英文 66→64。依赖图重新生成。

### 第五次独立重算：`B2`、`bgX`、`mpX` 一致，依赖图不再有 🟡

- 新启动的子代理做认知盲算。`B2`：订正 $R$ 定义后，$B_1$ 四点与 `eq:ABB1` 逐位一致，$B_2/(e_2-m_2)$ 的 MP 极限与 §6.4 一致。`bgX`：规格（`docs/charged_bh_motion/verification/blind/verif_blind5_spec.md`，另一子代理读程序起草、审查无泄露）补齐三阶输入；$X$ 表达式与我们从头重跑的结果逐项相同，12 个生成元下全部不变。`mpX`：三个值相同。三节点升为 🔵，🟡 归零（🔵 24）。
- 可复现性：`ck2iii_struct.py` 改为优先读现行 `*_light.pkl`；从头重跑 $X$ 链复现正文数值。
- 比对 $B_2$ 精确值时发现 `ab_closed2.py` 级数截断少一阶（`NN = K + 1`），其 $B_2$ 解析式错约 3%；改为 `NN = K + 2`，在盲算参数点数值复核一致。修正后的全符号重跑在 $m_1$ 四阶处耗尽内存，已停止，旧输出文件头注明 $B_2$ 行不可用。正文 $B_2$ 数值来自 `ab_numeric.py`，不受影响；$B_1$ 不受影响。
- 附录 D（中英）加第五次一段、更新统计；报告 `docs/charged_bh_motion/verification/blind/verif_blind5_report.md`，交付包 `docs/charged_bh_motion/verification/blind/verif_blind5_bundle.tar.gz`；计划进度行。

### 第四次独立重算：最终交付的比对（程序隔离，非认知盲算）

- Codex 最终交付：`Gcorr` 三处订正（潮汐两系数、$a_{22}$、规范矢量因子 $M$）全部一致，升为 🔵。`l0mass`：常数项与表 7 差 $q^4/6$，查明是一阶规范剩余自由度取法不同；把 Codex 的规范代入我们的程序，Hawking 常数项逐个相同，升为 🔵。附录 B.5（中英）补写剩余规范自由度与 Misner–Sharp 的平均方式（坐标角度平均；面积加权则差 $q^4/6$），表 7 加第二种规范一行，并指出常数项随规范改变。
- Codex 说明它审查规格时读过论文：依赖图、附录 D、报告都注明这一次是“程序隔离、非认知盲算”，与前三次区分。附录 D 第四次一段改写为最终状态。
- 仍为 🟡（pending）：`B2`（规格中 $R$ 定义已订正，待重算）、`bgX`、`mpX`（规格缺三阶 Fermi 数据与规范输入）。依赖图：🟡 3，🔵 21。

### 第四次独立重算：部分结果比对（`docs/charged_bh_motion/verification/blind/verif_blind4_report.md`）

- Codex 交回 A 部分与 B4 的一部分。`T1`、`naive`、`psi` 与我们一致（$\Delta'$ 与 `eq:Deltapfull` 一致到全部位数，趋近极端幂次 2），由 🟡 升为 🔵；`Gcorr` 的潮汐解订正系数 $-\tfrac32$、$+4$ 与磁型 $-\tfrac16$ 一致，$a_{22}$ 与规范矢量 pending。
- `B2`（A1）不一致，原因是我们规格第一版把 Bonnor 半径 $R$ 写成固定的 $\ell+m_2$（应由红移 $N$ 定出），已订正规格，待重算。`bgX`、`mpX`、`l0mass` 进行中。依赖图中未完成者标为“独立复算 pending”。
- 依赖图：🟡 8→5，🔵 16→19。附录 D（中英）加第四次重算一段并更新统计；计划进度行更新。

### 文中论证节点的集中说明；两条新定理（94 条）

- 逐个复核 19 个 📝 节点。补 Lean：`solv_necessary`（`Matrix.lean`，可解条件是必要条件：$A_Dd+Uu=s$ 有解则 $w_1A_Dd=w_1s$）、`vac_no_quadratic`（`FirstOrder.lean`，近区一阶场为零时二次、三次项为零）。`classify`、`vacprem` 的“能否进 Lean”写明已证部分。
- 依赖图开头新增“文中论证节点：为什么留在文中”：七类（解族与光滑性、微局部与奇异场结构、解空间与存在性、结构对称性、前提与归属、近似、汇总），每类写明原因与已证的代数部分。
- 附录 D 第三组 24 条、第五组 29 条、总数 94；README、计划同步。

### 依赖图说明文字更新

- 开头“Lean 形式化的现状与限制”删去“不在 Lean 里定义曲率、不做线性化计算”，加“进展”一段：一点处的曲率已在 `FermiCubic`、`Eom2` 中进 Lean，剩下张量计算的障碍是场随位置变化（Laurent 多项式上的求导、球谐投影与逐阶求解），不是缺洛伦兹几何。
- “能否进 Lean”的默认理由同步改写（原 14 处“Mathlib 缺洛伦兹几何”）；八个 🟡 节点注明第三轮盲算已发出。`docs/charged_bh_motion/verification/verif_plan.md` 进度表加“4′ 第三轮盲算”一行。

### 盲重算规格：第三轮（八个 🟡 节点）

- `docs/charged_bh_motion/verification/blind/verif_blind4_spec.md`：A 部分（AB 精确解：`B2`、`T1`、`naive`、`psi`）与 B 部分（近区：`bgX`、`mpX`、`l0mass`、`Gcorr`）的定义、约定、参数点与交付格式，不含结果；方括号注明英文版出处，供 Codex 审查泄露。交 Codex 盲算。

### Lean：单极修正与宇称计数（92 条定理）

- `mono_coeff`（`FirstOrder.lean`）：背景沿参数 $G_0(\mu)=G_0+\mu\delta G+\mu^2R$ 变化时，新背景上线性化算子的一次项是 $2\mathcal Q[\delta G,X]$；`AD_add`、`mono_matrix'`（`Matrix.lean`）：数据块对 $(M,q)$ 线性，$w_1\cdot AD(\delta M,\delta q)\cdot d_0=4(\delta qE-\delta Ma)$。依赖图 `mono` 由 📝 升为 ✅。
- `parity_table`：§3.5 宇称与时间反演的乘法表（只有 $c\times$电型、$c_{0i}\times$磁型）；`dimpar` 仍为 📝，注明乘法表已证、结构性前提留在文中。
- `check.sh` 的公理检查改为“只许依赖 propext、Classical.choice、Quot.sound 中的若干条”（`parity_table` 只用到 propext；`sorryAx`、`Lean.ofReduceBool` 仍会被拦下，已用样例核对）。
- 附录 D 第四组 18 条、总数 92；97 个节点中文中论证 19、Lean 35；README、计划同步。

### Lean：棒上 $\kappa_1$ 的公式由 AB 度规函数推出（89 条定理）

- 取 AB 原文式 (5)–(9)（arXiv:0706.1981），$H$、$f$、$\mathcal D$ 显式。`ab_kappa_ratio`：离开棒时 $H/(\rho^2f)$ 约去零因子 $x_1^2-\sigma_1^2$ 后等于有理式 `kapRatio`（用同一点两组坐标给出同一 $\rho^2$）；`ab_kappa_rod`：其在棒上（$x_1=\sigma_1$，$\cos\theta_2=-1$）的值正是正文的 $\kappa_1^2$。前提只是 Weyl 静态度规的 $\kappa^2=\lim H/(\rho^2f)$。
- 依赖图 `ABinv` 由 🟡 升为 ✅（97 个节点：我们的程序 8，Lean 34）。附录 D 第六组 10 条、总数 89；README、计划同步。

### Lean：`ℓ = 1` 电宇称结构的完备性 `eq:harm`（87 条定理）

- 用户指出许多节点先被标为“只有我们的程序 / 文中论证”，要逐个追问才做。逐个重审剩余 🟡/📝 节点后，从 `sector` 开始补做。
- `lean/ChargedBH/Isotropy.lean`：`harm_scalar`、`harm_vector`、`harm_tensor`。对常矢量 $V$ 线性、角向依赖为 $n$ 的三次以内多项式、系数张量在无穷小转动下不变的标量、矢量、对称张量，在 $|n|=1$ 下只有 `eq:harm` 的结构，见证系数显式给出；`eq:block-output` 同理。证书由精确有理消元求出（`lean/iso_gen.py`、`iso_certs.py`、`iso_mklean.py`，可重新生成）。
- 依赖图新增 `harmalg`（✅），`sector` 的“能否进 Lean”写明：(18)(20) 已证；(19) 中数据为多项式来自光滑性，各块互不混合依赖算子的对称性，留在文中。共 97 个节点、33 条 Lean。附录 D（中英）第二组 6 条、总数 87；`lean/README.md`、`docs/charged_bh_motion/verification/verif_plan.md` 同步。

### 编号补全与旧记号残留（中英）

- §6.2 的检验量 $T$ 与 §6.1 的 $r_+^2$ 原为不编号式，现编为 `eq:Tdef`、`eq:rplus`（记号表、依赖图节点 `T1`、`ABinv`、`ABinvalg` 同步）。其后式号后移两位（如 `eq:ABB1` 现为 (55)，`eq:r2L` 为 (59)），全部用标签引用。
- 旧记号残留：附录 B.4 与 §5.5 的 $6(Ma_2-qe_2)$ 改为 $E^{\rm eff}_2$；依赖图 `ABinvalg` 中 AB 参数 $\gamma$ 改为 $\varpi$。
- “节点与论文的对应”改为按论文顺序排列（中文版页码、式号），`eom2x` 一行逐个列出 (43)、(44)、(45)、(47)、(48)，并写明各式由哪条 Lean 定理证明。依赖图在论文最终编译后再生成。

### Codex 复查后的补充（84 条定理）

- Lean 接口闭合：`inv_series`（常数项为零的任意 $D$ 有 $(\eta-\eta D\eta+\eta D\eta D\eta)(\eta+D)=I$）、`Dm_c0`、`Gi_inv`（$\sum_s\mathrm{Gi}^{ms}G_{sn}=\delta^m_n$）、`norm_c0`、`sq_sq`（$\mathrm{sq}^2=-G\dot x\dot x$）；`Statement.lean` 重述 `eom2x_inverse`、`eom2x_sqrt`。
- 生成脚本修复：四个 `eom2x_*.py` 与两个 `fermi_cubic_*.py` 都在 `lean/` 下按顺序运行，直接写 `ChargedBH/*.lean`；主定理之后的手写定理移到模板 `eom2x_tail.lean.txt`；证书按符号名排序，重新生成结果确定（`FermiCubic.lean` 逐字节一致，`Eom2.lean` 只是证书项的次序变化，已重新编译）。README 写明运行顺序。
- 摘要、引言的“首次”限定为“耦合 Einstein–Maxwell 理论中带电小黑洞在一般电真空背景下的二阶运动方程”（中英）。附录 D 分别说明各定理的前提，并写入两条接口定理；Lean 总数 84，第五组 28 条。依赖图 `eom2x` 证据同步。

### Lean：二阶运动方程的显式形式 `eq:eom2x`–`eq:Nhh` 已形式化（82 条定理）

- `lean/ChargedBH/Eom2.lean`：在模 $\lambda^3$ 的截断代数 `J2` 中，把坐标时 Lorentz 力方程在 $g+\lambda h+\lambda^2j$、$F+\lambda f+\lambda^2k$ 中沿 $x=\lambda Z^{(1)}+\lambda^2Z^{(2)}$ 展开；各场在轨道上的值是其 jet 的 Taylor 多项式，背景为加速 Fermi 坐标（`FermiCubic` 的 jet，Fermi 形式不确定的三阶分量任意），扰动按对称、反对称读取任意数组。
- `eom2x`：$\lambda^2$ 系数等于 (44)–(48)（$g_{00}$ 三阶项以 $T$ 写出）。`eom2x_c0`、`eom2x_c1`：$\lambda^0$ 为零、$\lambda^1$ 即 (38)。`nzz_nabla`：$T$ 由 (46) 给出时与 (45) 的 $\nabla R$ 写法一致。前提只有零阶方程 $a=(q/M)E$、$T$ 对称与 $R_{0jik}$ 的 Riemann 对称性。三个分量各一个 `linear_combination`（证书 37 项），编译约 50 秒。
- 生成脚本：`lean/eom2x_proto.py`（SymPy 按 Lean 定义在 J2 中展开，3 秒）、`eom2x_target.py`、`eom2x_certs.py`、`eom2x_mklean.py`、`eom2x_head.lean.txt`。
- 依赖图 `eom2x` 升为 ✅（Lean 32 条，我们的程序 9 条）。附录 D（中英）：第五组 26 条，总数 82，写出主定理的内容。§5.3（中英）补一句“整个展开还在 Lean 中做了形式化验证”。`lean/README.md` 同步。

### 摘要与引言亮出二阶的首创主张（中英）

- 摘要：二阶运动一句后加“据我们所知，这是带电物体在电真空中二阶运动方程的首次推导，我们还在加速 Fermi 坐标中写出了它的完整显式形式”。引言“把同一方法推进到二阶”后加同样一句。与结论、§5.3 的表述一致。

### Lean：二阶显式方程形式化的第 1 步与 $g_{00}$ 三阶系数（78 条定理）

- `lean/ChargedBH/FermiCubic.lean`：Riemann 张量、其导数与协变导数由一点处的度规 jet 写成定义；Fermi 度规的一、二阶导数由 `eq:fermiacc` 确定，三阶只固定 Fermi 形式决定的三类分量，其余任意。`riem_E`（jet 给出的 $R_{0i0j}$ 即 $E$）、`g00_cubic`（$\nabla_{(k}R_{|0|i|0|j)}=3T_{ijk}-\tfrac43a_{(k}E_{ij)}$，即 `eq:g00cubic`）。27 个指标组合逐个 `linear_combination`，证书由 `lean/fermi_cubic_certs.py` 求出、`fermi_cubic_mklean.py` 写入。
- `lean/ChargedBH/Jet2.lean`：模 $\lambda^3$ 的截断幂级数 `J2`，证明常数项为零时 $u^3=0$、$(1+u)(1-u+u^2)=1$、$(1+u/2-u^2/8)^2=1+u$，以及平方根唯一。这是把 `eq:eom2x`–`eq:Nhh` 做进 Lean 的第 1 步，主定理待做。
- `Statement.lean` 重述 6 条，`check.sh` 通过（78 条，只依赖三条标准公理）。依赖图新增节点 `g00cubic`（✅，共 96 个节点、31 条 Lean），`eom2x` 的“能否进 Lean”改为“进行中”。附录 D（中英）与 `lean/README.md` 同步。

### 记号复查的四处订正（Codex）

- 荷质比的 $\xi$ 还有漏改：中文引言（$\xi\equiv|q|/M$、$q^2=\xi^2M^2$、$\xi\sim1$）、中英结论的 $\xi\to1$，都改为 $|q|/M$。
- 表 2 表注：“归类由计算机代数确定”改为“一种记账方式，按逐项关掉机制的方式归类”，并说明对同时受几种机制影响、或共享单项式的项，这样做不给出唯一的物理来源。$-\tfrac23+\tfrac12=-\tfrac16$ 的拆分保留。
- $M_{\rm tot}=m_1+m_2$、$Q_{\rm tot}=e_1+e_2$ 是两源系统的总质量、总电荷，不是“大源的”。记号表与 §6.1 正文（中英）一并订正。
- 记号表后说明：$\mu_1,\mu_2$ 是抽取交叉项的两个独立形式参数，不是“单参数族的参数”。英文 $H=-g(\xi,\xi)$ 的 norm 改为 squared norm。

### 表 2 的归类由计算机代数核对并订正（中英）

- 方法：`derivations/p1/code/eom2_attrib_derive.py` 分别去掉坐标时换算项 $\Gamma^0{}_{\alpha\beta}\dot x^\alpha\dot x^\beta\dot x^i$、归一化因子 $\sqrt{-g\dot x\dot x}$、逆度规中的 $h$，各重跑一次二阶展开；`eom2_attrib_compare.py`、`eom2_attrib_breakdown.py` 比较哪些项消失。
- 订正三处：$(\dot{\boldsymbol a}\cdot Z+\boldsymbol a\cdot\dot Z)h_{0i}$ 来自逆度规（升指标），不是红移。$-\tfrac43(\boldsymbol a\cdot Z)R_{0i0j}Z^j$ 来自 $g_{00}$ 三阶项，归入背景曲率。$-\tfrac16a_iR_{0j0k}Z^jZ^k$ 拆成归一化因子的 $+\tfrac12$ 与 $g_{00}$ 三阶项的 $-\tfrac23$。其余各项归类得到确认。
- 表注说明这一项的拆分和归类方法，第一行标题改为“背景曲率（含 $g_{00}$ 的三阶项）”，表后一段相应补半句。

### 记号统一与记号表（中英，Codex 审过计划）

- 电磁势扰动 $a\to\mathcal A$：一阶 $\mathcal A^{(1)}$（§4.1 起简称 $\mathcal A$），二阶 $b\to\mathcal A^{(2)}$。§5 中两阶同时出现处写全，如 $\mathcal A^{(1)\rm H}$、$\mathcal A^{(2)\rm R}$。逐处改，保留加速度 $a_i$、Kerr–Newman 的 $\bar a$、附录 B 的径向函数 $a_t(r)$ 与系数 $a_1$、附录 C.2 Gralla 原文的 $a_{21}$、$a_{22}$。未用 $\mathcal B$（已是磁型潮汐张量）。
- 远区数据 $e\to E^{\rm eff}$，二阶 $e_2\to E^{\rm eff}_2$。定义处写明不变性所指的是近区电磁规范 $\chi=\bar t\,(c\cdot\bar x)$；“规范无关的二阶均匀电场”改为“近区看到的二阶均匀电场”。
- 荷质比不再用 $\xi$，写作 $|q|/M$。AB 参数 $\gamma\to\varpi$。§5.3：$\mathcal L_i\to\mathcal K_i$，$N\to\mathcal N$，Schwarzschild 核对写作 $1-2m_{\rm S}/r$。
- §5.3 显式方程前补定义：$Z^{(1)},Z^{(2)}$，$\zeta=Z^{(1)}$（以质量偶极为零为前提），一阶、二阶正则场，$k^{\rm R}=\mathrm d\mathcal A^{(2)\rm R}$。
- §2 末尾加不编号的“记号表”（`longtable`，表后计数器减一，表号不变），八组约 50 项，表后一段说明一字多用的区分。
- 式号、表号、节号均不变。Lean 注释与 `lean/README.md`、`docs/charged_bh_motion/verification/verif_plan.md`、依赖图同步，附新旧记号对照，Lean 定理名（如 `data_e`）保留。

### §5.3 加二阶方程的结构示意与来源表（中英）

- (44) 之后加不编号的 Hessian 块矩阵示意：把坐标时加速度写成 $\mathcal F_i(x,\dot x;g,F)$，(44) 是它的二阶 Taylor 展开。$\mathcal L$、$\mathcal P$ 为一阶变分，$N^{ZZ}$、$N^{Zh}$、$N^{hh}$ 为二阶变分的三块。
- 新表 `tab:Nterms`（表 2）：行为五类来源（背景曲率、背景电磁场梯度、一阶场取在位移处、扰动度规升指标、坐标时与固有时之差），列为三块，每项恰好出现一次。原来逐类说明来源的一段相应改短。
- 其后表号后移一位（原表 2/5/7 → 3/6/8）。Lean 注释、`lean_gen.py`、`lean/README.md`、`docs/charged_bh_motion/verification/verif_plan.md`、依赖图中写死的表号同步。式号不变。

### §5.3 两处措辞（Codex 复查）

- 时间导数：改为“计算中允许 $\boldsymbol a,\boldsymbol E,\boldsymbol B,R_{0i0j},R_{0jik}$ 随时间线性变化，$\lambda^2$ 中实际出现的只有 $\dot{\boldsymbol a}$ 和 $\dot R_{0jik}$”，并注明 $\dot{\boldsymbol E}$ 经 $M\dot{\boldsymbol a}=q\dot{\boldsymbol E}$ 并入 $\dot{\boldsymbol a}$。
- “首次”一句改为：(44)–(48) 首次完整写出带电体在一般电真空中、度规与电磁正则场耦合时的二阶微扰 Lorentz 力方程的分量形式。不再逐项点名“所有含加速度的项”。Gralla 2012 一句保留，摘要与结论不变。

### 标明二阶显式方程的原创部分（摘要、§5.3、结论，中英）

- §5.3：不带电物体在真空中的显式二阶方程已由 Gralla 2012 给出；带电物体在电真空中的显式形式（所有含 $q/M$、背景电磁场和加速度的项）据我们所知首次给出。
- 结论：首次推出二阶方程一句后，加“并在加速 Fermi 坐标中完整显式写出 (44)–(48)”。
- 摘要：二阶运动一句后加“在加速 Fermi 坐标中写出了它的完整显式形式”。

### §5.3 两处表述（Codex 复查）

- “所有背景系数都保留时间一阶导数”改为“保留所有在 $\lambda^2$ 阶有贡献的背景时间导数”，列出 $\boldsymbol a,\boldsymbol E,\boldsymbol B,R_{0i0j},R_{0jik}$，并说明其余的为何不进入。核对写成两步：一般三阶系数形式与计算机代数逐项核对，代入 `eq:g00cubic` 化为 $\nabla R$ 形式的对称化代数单独核对。
- Schwarzschild 核对补出坐标构造：随静态 Killing 流拖动的空间标架是 Fermi–Walker 标架，静态切片外曲率为零，Fermi 时间是归一化的 Killing 时间。注明这是独立检验，不单独证明一般背景的公式。

### $g_{00}$ 的三阶 Fermi 系数显式推出（Codex 复查第 3 点）

- 新式 `eq:g00cubic`（中文版 (46)）：$g_{00}=-(1+\boldsymbol a\cdot x)^2-R_{0i0j}x^ix^j-\tfrac13\nabla_kR_{0i0j}x^ix^jx^k-\tfrac43(\boldsymbol a\cdot x)R_{0i0j}x^ix^j+O(x^4)$。
- 推导 `derivations/p1/code/fermi_g00_cubic.py`：二阶已知形式加一般三阶项，由 Riemann 定义算 $\nabla_kR_{0i0j}$（$\gamma$ 上 Christoffel 只有 $\Gamma^0_{0k}=\Gamma^k_{00}=a_k$），对 $(ijk)$ 对称化后解出三阶系数。
- 独立核对 `fermi_g00_cubic_schw.py`：Schwarzschild 静止观测者，静态时空中 Fermi 坐标的 $g_{00}=-f(r)/f(r_0)$，沿赤道面任意方向的空间测地线展开到 $s^3$ 与公式一致；去掉 $\tfrac43$ 项则不一致。
- (45) $N^{ZZ}$ 中 $-\tfrac32T_{ijk}Z^jZ^k+\tfrac12a_iR_{0j0k}Z^jZ^k$ 改写为 $-\tfrac13\nabla_kR_{0i0j}Z^jZ^k-\tfrac16\nabla_iR_{0j0k}Z^jZ^k-\tfrac43(\boldsymbol a\cdot Z)R_{0i0j}Z^j-\tfrac16a_iR_{0j0k}Z^jZ^k$（对称化代数已核对），不再出现 $T$。中英两版，说明推法与核对。
- 式号：`eq:g00cubic` 之后整体后移一位（`ck15a2` 现为 (50)，`ck2C` (51)，`ABB1` (54)）。图 4、依赖图重新生成。

### 二阶显式方程补项：$+\tfrac23\dot R_{0jik}Z^jZ^k$（Codex 复查）

- Codex 指出：Fermi 度规 $g_{0i}=-\tfrac23R_{0jik}x^jx^k$ 中的磁型曲率随时间变化时，$-\Gamma^i{}_{00}\supset-\partial_tg_{0i}$ 在二阶给出 $+\tfrac23\dot R_{0jik}Z^jZ^k$。原推导脚本把 $R_{0jik}$ 取为常数，漏了这一项，逐项核对用的是同一结果，因此也未发现。
- `eom2_explicit_derive.py` 改为 $R_{0jik}$ 随时间线性变化，重跑（约 80 分钟，$\lambda^2$ 项数 159→168）。其余被取为常数的背景量（$R_{ikjl}$、$T_{ijk}$、场的梯度）的时间导数在 $\lambda^2$ 不出现。
- `eom2_explicit_verify.py`：$N^{ZZ}$ 加入该项，对 $\dot R_{0jik}$ 同样施加 Riemann 对称性，三个分量差为零。新增 $q=0$、$\boldsymbol a=0$ 真空极限的单独核对（用未作 $M\boldsymbol a=q\boldsymbol E$ 代换的原始结果），差为零。
- 正文 (45) 中英两版加入该项，说明其来源，核对的说明改为“背景系数含时间一阶导数，$q=0$ 单独核对”。依赖图 `eom2x` 说明同步。
- 待议：$T_{ijk}$ 的显式形式（Codex 第 3 点）。

### 正文加入二阶运动方程的显式形式（§5.3，中英）

- 用户指出正文只有 (42) 一句话陈述二阶运动。现在在 (42) 后写出显式形式：`eq:LP` 定义一阶偏离算子 $\mathcal L_i$ 与一阶扰动力 $\mathcal P_i$，`eq:eom2x` 为 $\ddot Z^{(2)}_i=\mathcal L_i[Z^{(2)}]+\mathcal P_i[j^{\rm R},k^{\rm R}]+N^{ZZ}_i+N^{Zh}_i+N^{hh}_i$，`eq:NZZ`、`eq:NZh`、`eq:Nhh` 为三组二次项，并说明各项来源与两个检验（$\lambda^1$ 给出 (38)，P 规范 $Z=0$ 时化为 $\mathcal P[j^{\rm H},k^{\rm H}]=0$）。
- 推导：`derivations/p1/code/eom2_explicit_derive.py`（Lorentz 力方程在 $g+\lambda h+\lambda^2j$、$F+\lambda f+\lambda^2k$ 中沿 $x=\lambda Z^{(1)}+\lambda^2Z^{(2)}$ 展开到 $\lambda^2$，加速 Fermi 坐标，背景系数含一阶时间导数，$g_{00}$ 含一般三阶系数，一阶度规扰动含二阶导数）、`eom2_explicit_reduce.py`、`eom2_explicit_verify.py`（写出的式子与三个分量逐项一致，用到 $M\boldsymbol a=q\boldsymbol E$ 与 $R_{0jik}$ 的对称性）。第一次推导漏了 $h$ 的二阶导数（$Z^j\partial_j$ 一阶力的项），补上后重跑。
- 式号：(42) 之后新增五式，其后整体后移五位（如 `eq:ck15a2` 现为 (49)，`eq:ck2C` 为 (50)，`eq:ABB1` 为 (53)）。图 4、依赖图由 `.aux` 重新生成；Lean 注释中写死的“式 (45)”改为标签。
- 依赖图新增节点 `eom2x`（🟡，原则上可进 Lean，待做）。共 95 个节点，我们的程序 10。附录 D（中英）数字更新。

### §4.6 规范协变与式 (45) 进 Lean；🟡 节点理由逐个核对

- 用户指出 `gcov1` 的“能否进 Lean”理由不对。它不是张量计算，是李导数代入 `eq:eom1` 的有限代数。新文件 `lean/ChargedBH/GaugeCov.lean`：`Lg`、`dLg`、`LF`、`dLA`（李导数及其导数的 Leibniz 公式，jet 层面）；`gauge_cov`（规范模式满足齐次方程，只用 $Ma=qE$、$M\dot a=q\dot E$、混合偏导可交换）；`gauge_cov_coeff`（系数换成 $c$ 时残差为 $(c+\tfrac12)qE_i(\mathcal L_\xi g)_{00}$，系数由协变唯一确定）。
- 逐个核对 🟡 节点的理由：`gdiff`（`eq:ck2C`）同样是有限代数，做成 `gralla_diff`（$\xi$ 的各阶导数任意，只用 $M\boldsymbol a_1=q\boldsymbol f$ 及其时间导数）；`Gcorr` 的理由细化为“代数部分已在 L9 证明，代入是张量计算，缺因子 $M$ 是量纲判断”；其余（`bgX`、`mpX`、`l0mass` 为张量计算，`B2`、`T1`、`naive`、`psi` 为数值，`ABinv` 部分已证）属实。
- 共 72 条定理，`check.sh` 通过。依赖图：`gcov1`、`gdiff` 升为 ✅，共 94 个节点，我们的程序 9、Lean 30。附录 D（中英）：第四组 15 条、第五组 16 条，补写这三条定理。README 新增 `GaugeCov.lean` 的说明。

### 式 (34)(35) 进 Lean；paper-notes 补 N6

- `data2` 拆为 `dataalg`（✅）与 `data2`（📝，只剩“奇异场不进入”）。Lean（`FirstOrder.lean`）：`data_DA`（$D^A$）、`pullback_i0` 与 `data_DC`（$D^C$）、`pullback_F` 与 `data_e`（$e$ 由场强 $\bar F_{i0}$ 的张量变换读出，与背景势的规范无关）。共 69 条定理，`check.sh` 通过。
- `papers/charged_bh_motion/paper-notes.tex` 新增 N6：近区坐标的 Jacobian 与张量变换、$D^A$、$D^C$、$e$ 的逐项读出、势的读法中两半的来源、奇异场为什么不进入。`notes_check.py` 加 N6：一般二次背景势加任意二次规范函数，由势直接算出 $E^0-E^C=\zeta^k\partial_kF_{i0}+F_{ij}\dot\zeta^j$。这两个文件按现状不入库。
- 依赖图：共 94 个节点，Lean 28 个，`eom1` 上游 41 个。附录 D（中英）：第四组 13 条，补写远区数据的五条定理，数字更新。

### 近区一阶解的两式编号

- §4.2（中英）：电宇称部分的解 $H^A$、$H^D+H^F$、$H'$ 编为 `eq:near1`（现为 (31)），与远区奇异场对照的 $h_{00}$、$h_{ij}$、$a_0$ 编为 `eq:near1-S`（现为 (32)）。其后式号整体后移两位（如 `eq:eom1` 由 (36) 变为 (38)），两版一致。
- 图 4 按新式号重新生成；依赖图由 `.aux` 重新生成，`near1` 指向 (31)，`match1` 指向 (32)；`docs/charged_bh_motion/verification/verif_plan.md` 中写死的 `cconst` 式号改为 (33)；paper-notes N5 中引用的 `eq:xic` 改为“现为 (36)”。

### 式 (29) 独立核对通过，`Sr0` 升为 🔵

- Codex 以 ZP 公布的奇异势通式 (6.19) 与电真空 Hadamard 系数 (8.4) 为输入，在 Fermi 同时面独立取出 $r^0$ 阶、降指标、迹反转，五项全部一致，含 Lorenz 规范下 $h_{ij}$ 两种结构的分配。ZP 的 Hadamard 系数本身未重新推导。报告存为 `docs/charged_bh_motion/verification/verif_sr0_check.md`。
- 依赖图：`Sr0` 升为 🔵，依据栏写明范围。共 93 个节点：我们的程序 11、独立复算 16；`eom1` 上游 40 个，没有 🟡。
- 附录 D（中英）：统计改为“16 条经独立实现重算或独立核对”；一阶上游一句改回“没有只经我们自己计算的节点”，并说明 (29) 的核对方式。
- Codex 另指出：正文说 $a^{\rm S}_0$ 中 $-q^2E\cdot n/(2M)$ 来自“Coulomb 势乘红移因子”抓住了来源，更精确地说是光锥距离因子、平行移动与 Fermi 坐标下降指标的净结果。正文未改，待用户决定。

### 式 (28) 改为定义，式 (29) 改为“只经我们计算”

- `far1` 拆为 `gaugedef`（🏁 规范变换 `eq:gauge1` 的定义）、`LieA`（✅ Lean `lie_A`：$\mathcal L_\xi A=\xi\cdot F+\mathrm d(\xi\cdot A)$）与 `far1`（📝 引理 B）。共 64 条定理，`check.sh` 通过。
- `Sr0`（`eq:Sr0`）由 📝 改为 🟡：它是 Hadamard 展开的手算，属计算而非分析论证。依据栏写明与独立重算的近区解的交叉检验覆盖由方程定出的系数，不覆盖规范部分，也不是 Hadamard 展开本身的独立重算。目标 🔵：请 Codex 与 ZP 公布的奇异场逐项对照。
- 共 93 个节点：出发点 5、假设 5、文献 9、文中论证 20、我们的程序 12、独立复算 15、Lean 27。`eom1` 上游 40 个，其中 🟡 1 个（`Sr0`）。
- 附录 D（中英）：出发点改为五个；统计更新；一阶上游一句改为“只经我们自己计算的只有一处，即 (29)”，并说明交叉检验的性质；Lean 第四组 8 条。

### 式 (18)–(20) 的推导写进 paper-notes（N4）

- 用户问 (18)(19)(20) 为什么不进 Lean。判断：内容是标准的矢量、张量球谐分解，风险低，不进 Lean，改为在 `papers/charged_bh_motion/paper-notes.tex` 新增 N4 写出完整推导（原 N4 顺延为 N5）：对称性分块、$\ell=1$ 电宇称的一般形式与计数检验（无迹张量的电宇称模式在 $\ell=1$ 时为零）、时间反演、计阶（$\mathcal E_0$ 把 $\bar r^p$ 变为 $\bar r^{p-2}$，$\mathcal E_1$ 变为 $\bar r^{p-3}$）、数据必须是 $\bar x$ 的多项式、输出的形式。`notes_check.py` 加 N4 的机械验算（结构张成三维、多项式条件、平直 Laplace 的作用）。这两个文件按现状不入库。
- 依赖图 `sector`：依据栏写明盲算规格直接给出了 (19)，矩阵的独立重算不检验拟设本身；“能否进 Lean”改为逐项说明。

### 措辞：磁型系数不按式 (18) 的调和基

- Codex 复查 `026c22f` 通过，只指出式 (18) 定义的是电宇称调和基。附录 D（中英）与依赖图 `match1` 改为：电型部分按式 (18) 分解，磁型部分按 $(\boldsymbol B\times n)_i$ 的系数对照。这一轮复查结束。

### 按 Codex 复查订正（Lean 补全一轮，共 63 条）

- `match1`：新增 `sr0_mag`，`eq:Sr0` 的磁型系数 $2q$、$M$ 也与近区解对照，逐项匹配的电型、磁型两部分都在 Lean 中。
- `ABinv` 拆为 `ABinvalg`（✅：给定棒上 $\kappa_1$ 公式，在平衡条件下、分母不为零的范围内为常数；棒中点 $\sigma_1/\kappa_1$ 化为 $r_+^2$ 的表达式）与 `ABinv`（🟡：公式由度规函数取极限、面积关系 $\kappa_1A_1=4\pi\sigma_1$、$\mu$、$N$ 的定义）。共 91 个节点，我们的程序 11、Lean 26。
- `B1`、`ab_B1`、附录 D：写明 Lean 检验的是由按求导规则写成的定义导出的有理恒等式，求导规则及其应用未形式化。
- `ab_B1` 注释改为“取 $m_2=1$，$e_2=Q>1$”；依赖图说明中已证的 `Qid` 不再列为 📝；README 的随机核对改为“抽查部分陈述”；`Statement.lean` 去掉行尾空格。
- 附录 D（中英）：数字更新（91 个节点、63 条定理、第四组 7 条），视界一句注明分母不为零的范围与面积关系前提。

### AB 解视界上表面引力为常数进 Lean（共 62 条）

- 原以为需要 AB 解的完整度规函数。实际上 `ab_invariants.py` 已由 $\kappa^2=\lim H/(\rho^2f)$ 得到棒上 $\kappa_1(c)=\sigma_1[(y^2-\sigma_2^2)+\gamma^2(1-c^2)]/D(c)^2$，而“沿视界为常数”在平衡条件与 $\sigma_1^2$ 关系下是精确的多项式恒等式（对任意 $\varepsilon$，原脚本只逐阶检查过）。
- 证书：三条关系不构成 Gröbner 基，直接约化余项不为零。改为先对 $\sigma_1$ 作多项式除法，余项的两部分再被平衡多项式整除，得 $(N(c)D(0)^2-N(0)D(c)^2)K^3=A\,h_1+B\,\mathrm{bal}$（$K=\ell+m_1+m_2$）。`lean/ChargedBH/ABHorizon.lean` 用 `linear_combination` 检验，编译约 2 分钟。另证棒中点 $\sigma_1/\kappa_1$ 即正文的 $r_+^2$。
- 依赖图：`ABinv` 升为 ✅，前提写明（棒上 $\kappa_1$ 的公式来自度规函数取极限）。共 90 个节点：我们的程序 10、Lean 26。依赖图中标“可以”“原则上可以”的节点至此全部进了 Lean。
- 附录 D（中英）：第六组改为 8 条，去掉“视界上表面引力为常数没有做”。README、计划同步。

### AB 解的检验体极限与 $B_1$ 闭式进 Lean（共 60 条）

- `lean/ChargedBH/ABExact.lean`：用 `ab_closed2.py` 的有理参数化（$v,d>0$）。`bonnor_limit`：平衡条件一阶解与各量首项（`Real.sqrt`，逐个证明等于有理式）给出 $B_0=1$。`ab_B1`：各量一阶系数按积、商、$\sqrt x$ 的求导规则写出，平衡条件解到二阶，$B_1$ 等于 `eq:ABB1`。中间量闭式由 SymPy 生成：同样的一阶链在 SymPy 中先复现 `eq:ABB1`（差为零），再导出 `a₂`、`g₂`、`S₃`、`σ'`、`W'`、`r₁'`、`μ₁'`、`N₁`、`sq₀`、`sq₁`、`R₁`、`B₁` 的因式分解形式写进 Lean，每个都由 `field_simp`、`ring` 检验。
- 依赖图：`Bon0`、`B1` 升为 ✅；`ABinv` 注明“原则上可以，不做”（需完整度规函数，估计数天，与用户商定）。共 90 个节点：我们的程序 11、Lean 25。
- 附录 D（中英）：第六组改为 6 条（AB 两条、近极端拉氏量四条），并说明视界上表面引力为常数一项没有做。README 同步。

### 剩余的手写代数与近极端拉氏量进 Lean（共 58 条）

- `lean/README.md` 重写：逐个文件详细说明内容、按论文的节列出覆盖范围。
- `FirstOrder.lean`：`testbody`（`eq:testbody`，给定文中列出的联络、红移与场强）、`cconst`、`limits`（表 1）、`qident_coeff`、`qident`（`eq:Qident` 的系数，协变性是前提）、`sr0_harm`（`eq:Sr0` 与近区一阶解在调和基下对照）。
- `NearExtremal.lean`：`eq:r2L`，检验体拉氏量在 $\eta=\delta=v^2=0$ 处的值与三个一阶偏导数（`HasDerivAt`）。
- 依赖图：`testbody`、`cconst`、`limits`、`Qid`、`match1`、`r2L` 升为 ✅，依据写明各自的前提。共 90 个节点：出发点 4、假设 5、文献 9、文中论证 21、我们的程序 13、独立复算 15、Lean 23。
- 附录 D（中英）：Lean 分六组，新增“第 3、4 节的手写代数”与“近极端拉氏量”两组，数字更新；“手写代数留在文中”一句改为“也都在 Lean 中证明”。
- 剩下标“原则上可以”的：AB 精确解的 `ABinv`、`Bon0`、`B1`。

### 渐近展开的唯一性进 Lean

- `Hierarchy.lean`：`coeff_zero`（若 $\lambda^k(a+\lambda r(\lambda))=O(\lambda^{k+1})$ 且 $r$ 在 0 附近有界，则 $a=0$）、`pow_isBigO_pow`、`hier_unique`（截断到三阶的近区场使 $\mathcal E^{(1)}+\mathcal Q+\mathcal C$ 为 $O(\lambda^4)$，则 `eq:hier` 三行成立）。用 Mathlib 的 `IsBigO`。前提 $O(\lambda^4)$ 来自场方程与展开的余项，不在 Lean 中。共 48 条，`check.sh` 通过。
- 依赖图：`hier` 升为 ✅（类别 A），依据写明前提来自 `nearexp`。统计：文中论证 25、Lean 17。
- 附录 D（中英）：第二组改为 3 条并写入唯一性定理，数字更新。

### 式 (16)、(14) 进 Lean；原则：能进 Lean 的都进

- 用户定下原则：能进 Lean 的都要进 Lean（已记入记忆与计划）。
- `lean/ChargedBH/Hierarchy.lean`：`hier`（把 $\delta=\lambda G_1+\lambda^2G_2+\lambda^3G_3$ 代入 $\mathcal E^{(1)}+\mathcal Q+\mathcal C$，前三阶系数即 `eq:hier`，因子 2 来自 $\mathcal Q$ 的对称性，余项为 $\lambda^4$ 乘多项式）；`rn_iso`（各向同性 RN 闭式展开到 $1/\bar r^2$ 即 `eq:RN`，余项为 $\bar r^{-3}$ 乘正则有理式）。Lean 发现了手抄 $A_0$ 余项时漏掉的负号。共 47 条，`check.sh` 通过。
- 依赖图：`hier` 拆为 `nearexp`（🏁 定义 (13)、(15)）、`hieralg`（✅）、`hier`（📝，只剩渐近展开的唯一性）；新增 `RNalg`（✅）。共 90 个节点：出发点 4、假设 5、文献 9、文中论证 26、我们的程序 15、独立复算 15、Lean 16，`eom1` 上游 39 个。
- 附录 D（中英）：出发点改为四个，Lean 分四组（第 3 节 2 条为新增一组），数字更新，手写代数的例子改为 (35)、(31)。

### 按 Codex 复查订正（代入一轮）

- 式 (9)、(10)（中英）：注明等号指渐近展开，截断到任意有限阶 $N$ 时误差为 $O((\alpha+\beta)^{N+1})$，光滑性不保证无穷级数收敛，后文只用有限阶。附录 D 相应改为“逐有限阶成立的双重渐近展开”，并说明 Lean 定理也只对有限截断成立。依赖图 `ordmatch` 的陈述同步。
- “能否进 Lean”一栏：计算节点不再统一写“大规模张量计算”，按性质分写。张量计算（矩阵、近区解、源项、第 5 节各计算等）维持原句；`RN`、`match1`、`r2L` 为有限代数，原则上可以；`ABinv`、`Bon0`、`B1` 为 AB 精确解的显式代数，原则上可以但代价高；`B2`、`T1`、`naive`、`psi` 为高精度数值，需经验证的区间算术；`fifth` 注明是自写符号程序（非盲算），一般 $e_2$ 为归纳；`ddecay` 为积分发散的分析判断；`dmag` 区分计算与完备性分析；`ordmatch` 改为“部分已证”。
- Lean `double_near` 注释：说明这是整数次幂的恒等式，对 $\bar r=0$ 也成立，论文的代入只在 $\bar r>0$ 使用，场系数取值点对应不在其中。`check.sh` 通过（45 条）。

### 式 (9)→(10) 的代入进 Lean；对应表加“能否进 Lean”一栏

- Lean `double_near`（`Scaling.lean`）：代入 $\alpha=\lambda\bar r$、$\beta=1/\bar r$ 后 $\lambda^j r^{i-j}$ 化为 $\lambda^i\bar r^{i-j}$，对有限截断的双重和成立。共 45 条，`check.sh` 通过。
- 依赖图：`ordmatch` 拆为 `ordalg`（✅）与 `ordmatch`（📝，展开的存在由假设 (iii) 给出）。共 87 个节点，Lean 14 个。
- “节点与论文的对应”表新增“能否进 Lean”一栏：每个节点写明能或不能的理由。式 (7)–(9) 注明为分析（光滑性推出带余项的展开、极限读出稳态性），Mathlib 有一元与多元（积分余项）的 Taylor 公式，但从假设 (iii) 到本文所需的展开与余项估计要自建大量分析，代价大、风险低（原写“只有一元 Taylor 定理”有误，已订正）。仍可进 Lean 而未做的 5 个：`hier`、`Qid`（读系数一步）、`limits`、`testbody`、`cconst`。
- 附录 D（中英）：数字更新（87 个节点、45 条定理、一阶上游 36 个），Lean 第一组改为 7 条并说明代入一条的范围。

### 按 Codex 复查订正（标度对称一轮）

- §2.2（中文）：“任意常数 $c$”改为“任意非零常数”，与 Lean 和英文版一致。
- 附录 D（中英）：一阶上游一句只说图 4 中从计算到 (36) 的代数步骤在 Lean 中证明；Lean 一节改为“涉及计算结果的定理……”，并说明标度一组检验的是场方程本身的代数结构；末段把范围限定为列出的关键计算与列出的代数步骤，余下风险加上手写代数与仍只经我们程序计算的部分；“两轮重算”改为“三次”。
- Mathlib 的限制改为“已有黎曼流形上的 Levi-Civita 联络，但缺少可直接用于洛伦兹时空 Einstein–Maxwell 方程的整套形式化”（论文中英、依赖图开头、README、`Scaling.lean`、`Statement.lean`）。
- `scaled_components` 的范围收窄为分量缩放，场的取值点对应与从一点回到整个场列为留在文中的两步（论文、依赖图 `scalealg`、Lean 注释）。
- `ddecay` 的旧“不升级”说明在依赖图节点、图后说明与计划中同步更新。
- 计划中的再分类注明针对拆分前的 27 个节点，互不重叠的计数为 7 + 1 + 1 + 18；式 (5) 另行拆为 `scaled`。
- `lean/README.md`：统计改为 44 条，`Statement.lean` 的描述更新，“全部有限代数”收窄。
- 中文附录 E 去掉四处分号。
- `check.sh` 通过（44 条），两版编译无 Overfull、无未定义引用。

### 文中论证节点再分类；标度对称进 Lean；依赖图开头加“Lean 形式化的现状与限制”

- 27 个 📝 节点逐个分类（`docs/charged_bh_motion/verification/verif_plan.md`“文中论证节点的再分类”）：纯代数可进 Lean 7 个，其实是定义 2 处，手算计算 1 个，真正的分析论证或汇总 18 个。
- `lean/ChargedBH/Scaling.lean`：坐标 jet 层面的标度对称，联络、Ricci、Einstein 张量、$4\pi T$ 不变，$\nabla_bF^{ab}$ 乘 $c^{-3}$，场方程逐点保持，近区分量关系 `eq:scaled-comp`。`Statement.lean` 新增 6 条，`check.sh` 通过，共 44 条定理。`lean/scaling_defs_check.py` 用同样的式子验证 RN 满足方程、Schwarzschild 的 Ricci 为零，反例不满足。
- 依赖图：`scaling` 拆为 `scaled`（🏁 定义 `eq:scaled`）、`scalealg`（✅）、`scaling`（📝 从 jet 到场）；`Rdef` 改归 🏁。共 86 个节点：出发点 3、假设 5、文献 9、文中论证 26、我们的程序 15、独立复算 15、Lean 13。文档开头新增“Lean 形式化的现状与限制”（Mathlib 没有洛伦兹几何，以及本计划的分工）。
- 附录 D（中英）：节点与 Lean 定理的数字更新，Lean 一节加标度对称一组并说明 Mathlib 的限制；“一阶上游凡属计算或代数的都已检验”收紧为“由程序完成的计算都已独立重算，从计算到结论的代数在 Lean 中证明”，并注明还有几步手写代数留在文中。

### 依赖图新增状态“出发点”：场方程与约定单列

- 用户指出式 (1)–(3) 是第一性原理的方程，不是“文中论证”。依赖图新增状态 🏁 出发点（类别 O，图中紫色），`conv` 改归此类，依据栏写明可检查的只有约定的一致性（Codex 验算 $4\pi$，三次盲算按同一约定从头计算并与我们一致）。其余 27 个“文中论证”节点核对后归类不变。
- 统计：出发点 1、假设 5、文献 9、文中论证 27、我们的程序 15、独立复算 15、Lean 12。
- 附录 D（中英）：证据种类加“出发点”并说明，统计句更新。

### 引言指向附录 D；附录 D 加“首次”的限定表述

- 引言（中英）结构段：附录 A–C 的内容单列，新增一句说明附录 D 的核验（独立实现重算主要计算，从计算到结论的代数在 Lean 中机器检验），附录 E 记录计算的实现。
- 附录 D 导言（中英）：引 PhysLean（Tooby-Smith 2025）作背景，并写“就我们所知，在自力和小天体运动的问题中，这是第一次用定理证明器检验推导中的代数步骤”。检索未见此领域的先例（PhysLean 系列为一般物理形式化）。
- `refs.bib` 新增 `ToobySmith2025HepLean`。两版文献各 67 篇。

### 英文附录 D、E（Codex 翻译）检查；中文附录 E 恢复为无表格版本

- Codex 把附录 D、E 译入 `paper_en.tex`，并去掉了程序对照表（提交 7c007c3、376c52a、69ea1d4）。核对译文与中文版一致，两处小改：`Colours` 改为美式拼写，`a proposed solution of an equation` 改为 `an explicit solution satisfying an equation`。
- 中文版附录 E“计算的实现”按英文版恢复为只有文字、没有程序表的版本，`papers/charged_bh_motion/drafts/app_code_cn.tex` 删除。
- 两版编译无 Overfull、无未定义引用。

### 附录 D 按 Codex 复查订正；`ddecay` 升为 🔵

- “对每条定理做随机核对”改为“对部分陈述”（`numeric_check.py` 只抽查代表性陈述）。
- D.2 改写为三次独立重算（阶段 2 一次，阶段 4 的 V1–V3 与 V4 各一次），与比对报告的轮次一致。
- D.3 补 S6（$I_1$ 与极端不变量）与 S11（质量通量的条件式代数），并写清降阶第二解只检验了降阶方程与 $v'=D^{-2}$ 的代入。
- 依赖图：`ddecay` 由 🟡 升为 🔵，依据是阶段 4 第一轮盲算方独立分析了视界奇性，结论一致（`docs/charged_bh_motion/verification/blind/verif_blind2_report.md` V2）。真空二阶上游不再有 🟡。D.1 的统计相应更新（🟡 15、🔵 15）。
- “节点与论文的对应”表：保留节点原文，标签换成式号；页码优先取节点位置栏中的方程，否则取小节首页（如 `eom1alg` 为 21 / 22）；小节标题去掉 `\texorpdfstring`。
- `papers/charged_bh_motion/drafts/app_code_cn.tex`：把“每个结果都有独立的核对方式”收窄，注明放回时要区分独立实现与内部一致性检验。

### 去掉附录“计算的实现”；图 4 放大

- 按用户要求，附录“计算的实现”（含程序对照表，原表 8）从 `paper_cn.tex` 移到 `papers/charged_bh_motion/drafts/app_code_cn.tex`，代码公开后再放回。附录 D 末句改为“全部计算程序目前没有公开，可以向作者索取”。
- 图 4：图例移入图题，节点字号加大，图宽 0.85 倍版心，和正文同页。

### 附录 D 加简化依赖图；依赖图文档加节点对应表

- 附录 D 加图 `figures/verif_chain_cn.pdf`（由 `papers/charged_bh_motion/figcode/fig_verif_chain.py` 生成，英文版 `verif_chain_en.pdf` 同时生成）：一阶运动方程的依赖链，14 个节点，按证据种类上色。
- `docs/charged_bh_motion/verification/verif_blueprint.md` 在图下新增“节点与论文的对应”表：84 个节点各自的小节标题、方程编号与中英两版页码（由 `.aux` 读出）。

### 附录 D“结论的核验”（中文初稿）

- `papers/charged_bh_motion/paper_cn.tex` 新增附录 D（原“计算的实现”顺延为附录 E）：依赖图（84 个节点的证据分类，一阶上游无只经我们程序计算的节点）、两轮独立重算（做法、访问审计、比对结果与限制）、Lean 中的 38 条定理（两组，“给定计算结果之后的代数”）、剩余量闭式的范围、没有机器检验的分析步骤。待用户审阅，英文版随后。

### 阶段 5：符号 $Q$ 推导的尝试（未完成）

- `derivations/p1/code/ab_fifth_symbolicQ.py`：平衡条件逐阶精确求解（原不动点迭代在每阶只按 $Q^2/(l+1)$ 收缩，不能有限步收敛），局部质量的两个根式用有理参数化消去。$Q=3/2$ 上复现闭式，$\varepsilon^0,\varepsilon^1$ 残差为零。
- $Q$ 取符号：组装 $H,\Phi$ 一步超过一小时，按与用户的约定停止。正文保留“由六个精确结果归纳”的措辞。
- 计划：阶段 6（Lean v2）推迟到投稿之后；下一步写附录 D。

### 阶段 5 范围收紧（Codex 意见）

- Codex 核对：中英 §6.3、程序输出与换元无误，六个固定 $Q$ 零差，首项为 $(Q^2-1)^2/5$。指出一般 $Q$ 的闭式是归纳加抽查，不是符号 $Q$ 的证明。
- 正文 §6.3（中英）：闭式改称“由六个精确结果归纳”，明说对一般 $e_2$ 不是推导，并注明对算过的六个 $e_2$ 首项系数是精确推出的。中文附录代码表注明“六个 $e_2$”。
- 依赖图 `fifth` 节点与计划进度表写明证明范围。符号 $Q$ 推导列为可选。

### 阶段 5：系数 1/5 的符号推导

- `derivations/p1/code/ab_fifth_symbolic.py`：把 `ab_rule3p.py` 改写为双变量截断级数的精确有理运算。第一版截断时先乘后除以 $r$，丢了 $r^1$ 项，结果不对；逐项与数值程序对照找到后，放宽两阶截断修正。
- 六个有理 $Q$（$l$ 取符号）：$\varepsilon^1$ 残差恒为零，$R^{-3}$ 系数都精确为 $(Q^2-1)^2/5$。得到闭式 $\Delta'=\frac{(Q^2-1)^2}{5}\frac{l^2-l/4+5(Q^2-1)/4}{(l+1-Q^2)^3(l^2+Q^2-1)}$，在另两个 $Q$ 与三个新点上精确检验（`ab_fifth_check.py`，日志 `ab_fifth_symbolic_out.txt`）。$Q=3/2,R=11$ 处与数值程序 18 位一致。
- 依赖图 `fifth` 节点 🟡 → 🔵。
- 正文 §6.3（中英）：数值外推一句改为闭式 `eq:Deltapfull`（$\Delta'=(e_2^2-1)^2(4R^2-9R+5e_2^2)/[20(R-e_2^2)^3(R^2-2R+e_2^2)]$），写明 $R$ 依赖是推导的、$e_2$ 依赖由六个值读出并检验，`eq:Deltap` 为其首项，并注明与此前数值外推一致。中文附录代码表加一行。

### 阶段 4 完成：Codex 复查 S1–S12，依赖图升级

- Codex 复查：`check.sh`、`numeric_check.py` 通过，两个生成脚本复跑无差异，S12 前提确取自盲算方程；S1–S5、S8、S11、S12 的陈述与条件式结论相符，S9、S10 暂不做的理由成立。
- 按其意见：S7 改为接到自旋解（陈述中验证 `h₀`、`w` 满足 `eq:dip-mag`，由其 $1/r$ 系数读出 $J$ 与 $\mu$，得 $g=2$）；S6 注明不证 $I_2,I_3$ 的方程组，`dipsol` 节点的陈述相应收窄；`lean/README.md` 更新第 5 节的覆盖与不覆盖。
- 依赖图：`dipsol`、`ck15alg`、`massalg`、`crosscert` 升为 ✅。计划进度表：阶段 4 完成。

### 阶段 4：Lean S1–S8、S11、S12

- 新文件：`Laurent.lean`（Laurent 多项式与逐项求导，`LP.hasDerivAt` 证明逐项求导就是通常的导数）、`Second.lean`（S1–S8、S11）、`CrossCert.lean`（S12 证书，由 `lean_gen_s12.py` 从盲算第二轮的方程文件生成）。
- S1–S3：`eq:ck15` 的规范抵消、化为 `eq:ck15a2`、即主关系。S4：三个磁型解满足 `eq:dip-mag`（自旋解用 $J$ 参数化）。S5：$H_0=r$ 满足 `eq:dip-ode`，降阶公式，$v'=1/D^2$ 满足降阶方程，且 $-2D'/D^3$ 确为其导数。S6：$I_1$ 满足方程，$q=M$ 时 $I_1=0$ 及 $I_2,I_3$ 的形式。S7：外场解无 $1/r$ 项，$g=2$。S8：极端闭式满足方程。S11：通量系数代数。S12：盲算方程组中五条不含双线性源的方程线性组合出 $a_2$ 条件（系数由 SymPy 求出，Lean 检验）。
- `check.sh`：38 条定理，零警告，只依赖三条标准公理；`numeric_check.py` 加入 S1–S12 的随机检验，通过。
- S9（$\ell=2$）、S10（MP 三个分数）暂不做：前者需先导出显式方程组，后者没有 $X$ 的闭式。
- 附录 B.4（中英）：交叉源辅助关系注明“在我们的规范代表下”。依赖图加 `ck15alg`、`massalg`、`crosscert` 三个代数引理节点，待 Codex 复查后升级。

### 阶段 4 第二轮（V4）比对：运动条件通过

- Codex 比对（`c00320a`）：含 $\boldsymbol a_2$ 的三条运动条件两边逐系数一致，为 $6M\boldsymbol a_2-6q\boldsymbol E_2-(M^2-q^2)(h_E+2h_F)=0$（`eq:ck15` 的静态部分），没有背景场与一阶数据的乘积；另有 18 条条件直接一致。三条 Maxwell 辅助条件两边系数不同，原因是两边“自由参数置零”得到的低阶场代表不同，尚未做规范映射；它们只约束远区一阶场的 $r^2$ 系数。
- Codex 修正了我方 `ck2nz.py` 的列划分（原把远区 $r^2$ 数据当作未知量，导致导出的条件为空），并让 `ck2nz_analyse.py` 可从缓存复现 24 条条件；核实第一轮 V3.2 虽调用旧逆度规级数，但所取阶数足够，不受影响。
- 依赖图：`cross0` 升为 🔵，注明覆盖的是运动条件，三条辅助条件待规范映射。问题记录加这一项，并建议附录 B.4 给出的 $2a_B-4a_C$ 关系注明“在我们的规范代表下”。

### 阶段 4 第二轮（V4）盲算完成，访问审计干净

- 盲算方（全新子代理，仓库外 `blind3/`，可复用上一轮盲算目录副本）约 17 分钟完成，自检全部通过，包括极化恒等式（14 个分量、$\varepsilon^0$–$\varepsilon^3$ 一致且非空）。
- 盲算方指出上一轮 `lib.mac` 的逆度规级数只在扰动从 $\varepsilon^1$ 开始时正确；本轮已延长。上一轮 V3.2 的外场部分从 $\varepsilon^0$ 开始，请 Codex 比对时核对。
- 访问审计：48 次 Bash，路径只在盲算目录与 Maxima 安装目录内（另读了它自己后台任务的输出文件），无网络访问。
- 存档 `blind3_*`；我们一方 `blind3_ours.txt`（`ck2nz.py` 的低阶场与三阶方程、条件）。报告 `docs/charged_bh_motion/verification/blind/verif_blind3_report.md` 第 1–3 节已填，比对交 Codex。

### V4 规格按 Codex 审查补正

- Codex：无泄露。补两处：“自由参数取零”依赖消元顺序，要求盲算方逐个列出置零的系数并交付完整的 $U_b$、$U_1$ 与所用规范，比对时先对齐低阶场规范；$\varepsilon^0\bar r$ 上除三项数据外的九个结构作为规范选择直接取零。自检改为必做的极化恒等式（直接取 $\mu_1\mu_2$ 系数与 $Q[U_b+U_1]-Q[U_b]-Q[U_1]$ 逐分量一致），带 $\mu_1\mu_2$ 的规范检验保留为可选，并注明只检验齐次算子。
- 交付版生成，上一轮盲算目录复制到其 `round1/` 下。

### 阶段 4 第二轮（V4）盲算规格草稿（docs/charged_bh_motion/verification/blind/verif_blind3_spec.md）

- 设定：背景只保留均匀场 $\boldsymbol E,\boldsymbol B$ 与加速度 $\boldsymbol a_0$，一阶数据 $\boldsymbol f,\boldsymbol b,\boldsymbol a_1$；用 $\mu_1,\mu_2$ 区分两类数据，只取 $\mu_1\mu_2$（双线性）部分。近区一阶场 $U_b$、二阶场 $U_1$ 的自由参数取零；三阶双线性场取最一般 $\ell=1$ 拟设，二阶数据按上一轮命名；只考虑静态。
- 任务：报告全部三阶条件、含 $\boldsymbol a_2$ 的条件是否含双线性源、其余含双线性源的条件；交付原始方程、变量划分与行最简形。
- 按 Codex 意见，盲算方可复用上一轮盲算方的程序与结果（放在其工作目录的 `round1/` 下），不接触我们一方的结果；提醒不用 ctensor 的 `ctayswitch`。待 Codex 审查泄露。

### 阶段 4 第一轮比对通过；正文 (dip-ode) 措辞订正

- Codex 比对（提交 `14f4894`）：V1 在 $q\neq0$ 的范围内，我方 27 条三阶条件经自由参数转换后逐条与盲算相同，含 $\boldsymbol a_2$ 的条件就是 `eq:ck15`；$q=0$ 需单独消元。V2 偶极方程与响应一致，$\ell=2$ 通解经规范参数映射后十组系数一致；V3 通量系数与 $(0i)$ 零源一致。
- 依赖图：`ck15`（注明 $q\neq0$）、`dmag`、`dinv`、`mass`、`l2tid` 升为 🔵。`ddecay`（视界判断）不升级。真空二阶 `eom2vac` 上游只剩 `dipsol`（Lean S4–S6 计划中）和 `ddecay`。
- 正文订正（中英）：(dip-ode) 不是“Einstein 方程的一个分量”，而是 Einstein 与 Maxwell 方程的组合（两边的计算都如此）；§5.1 与附录 B.2 两处措辞已改，方程与解不变。
- 计划进度表更新；问题记录加 V1 的 $q=0$ 待办。

### 阶段 4 第一轮盲算完成，访问审计干净

- 盲算方（全新子代理，仓库外 `blind2/` 目录，Maxima ctensor）约 37 分钟完成 V2、V3、V1，自检全部通过，12 处自行判断记在 notes。它发现 ctensor 的 `ctayswitch` 截断模式有误（只对 $N-1$ 阶正确），因此没有使用，改为自行截断；阶段 2 的盲算也没有用这个模式。
- 访问审计：113 次工具调用（112 Bash、1 Read 读规格），路径只在盲算目录与 Maxima 安装目录，无网络访问。
- 存档：`blind2_results.json`、V1 的原始方程与行最简形、`blind2_maxima_run.tar.gz`；我们一方的结果 `blind2_ours.txt` 及导出脚本 `blind2_ours_export.sh`。报告 `docs/charged_bh_motion/verification/blind/verif_blind2_report.md` 第 1–3 节已填（含两边变量的命名对应），比对交 Codex。

### 第一轮盲算规格按 Codex 审查补正

- Codex：无泄露（规范矢量形式与 2/3 是输入约定）。按其意见补：V1 中数据替换通用拟设的相应系数（按命名写明 `A_1_1` 等），时间导数只对独立数据与自由参数引入新符号，已解出的系数按解求导，$m=2$ 的条件求导后在 $m=3$ 施加；V3 只取 P 规范的一阶外场部分（不含常数场与单极修正），先独立求出加速度再代入，并报告代入前的表达式；V1 另交原始方程、变量顺序、数据与未知列划分及行最简形矩阵，供按行空间比对；$\ell=2$ 输出包含 $\bar g_{ij}$；$q=0$ 单独处理。
- 交付版重新生成。

### 阶段 4 第一轮盲算规格草稿（docs/charged_bh_motion/verification/blind/verif_blind2_spec.md）

- V2：完整 RN 背景上的 $\ell=1$ 磁宇称与电宇称（方程、Laurent 多项式通解、规范不变量的构造与取值、$H_0$ 方程的两个解及视界行为），以及近区 $\ell=2$ 潮汐响应（数据归一化与我们的程序一致，要求给出含规范参数的通解，供 Codex 判断我们的解是否属于其中）。
- V3：平直背景上 $\ell=0$ 时间奇扰动的通量恒等式与 ADM 质量，以及一阶外场部分乘积的 $\ell=0$ 源。
- V1：真空背景近区 $m=2$、$m=3$ 的完整拟设与计阶规则，12 个结构的命名约定（`X_k_p`，`d` 前缀表示 $t_0$ 导数）以便比对，任务为报告全部条件、含 $\boldsymbol a_2$ 的条件及其规范不变性。
- 不含任何结果；交付版去掉出处注记，放在仓库外的临时目录。待 Codex 审查泄露。

### 阶段 4：V4 改为必做第二轮，ℓ=2 潮汐解纳入 V2

- V4（电真空交叉项）改为必做，单独作为第二轮盲算，在第一轮 V1–V3 比对验收之后进行；第二轮可复用盲算方自己的背景定义与方法，不得读我方结果。S12 以 V4 为前提，验收要求 S1–S12 因此一致。
- V2 增加：在近区所需阶上独立求出 $\ell=2$ 潮汐解，供 Codex 与我们一方的解比较，`l2tid` 目标改为 🔵。

### 阶段 4 按 Codex 意见修订

- 新增 S11（质量通量的系数代数，条件式）与 S12（给定三阶方程组后交叉项系数为零的线性代数证书，条件式）。
- S7 收紧为“所列外场显式解的 $1/r$ 偶极系数为零”，物理上的 $\chi=0$ 留给 V2 与文中论证；$g=2$ 写明定义与 $M\neq0$。
- 写明参数范围与分母：S4 改用 $J$ 参数化或加 $q\neq0$；视界相关陈述区分非极端与极端。
- $\ell=2$ 方程明确列入 V2；验收与升级规则改为只升级计算节点，`ddecay` 的视界判断、`dip0`、`eom2vac`、`eom2ev`、`eom2` 保持“文中论证”。

### 阶段 4 的 Lean 补充三项（S7–S10）

- S7：`dmag` 的代数部分（外场解无 $1/r$ 偶极项故 $\chi=0$；$\mu=qJ/M$ 即 $g=2$）。S8：`ddecay` 极端情形闭式满足 (dip-ode)。S9：`l2tid` 的 $\ell=2$ 潮汐解满足方程（V2 规格中一并请盲算方推出 $\ell=2$ 方程）。S10：`mpX` 给定 $X$ 公式后三个分数不为零。
- 各条写明不证明的部分（完备性与视界、非极端的积分与渐近、解与公式的来源）。`cross0`、`bgX` 的线性代数证书等独立复算后再定。

### 计划新增阶段 4：第 5 节的独立复算与 Lean

- 第 5 节此前既无独立复算也无直接的 Lean 定理（L3、L6 只验证它再次使用的主关系）。按作者要求在阶段 3 之后插入新阶段 4：独立复算 V1 真空三阶条件 (ck15)、V2 诱导偶极的完整 RN 问题、V3 质量不变（必做，合成一次盲算），V4 电真空交叉项（建议），V5 只含背景项与 MP 检验、V6 与 Gralla 定义之差（可选）；Lean S1–S6 写成“给定条件或方程之后的代数验证”（ck15 的规范抵消、化为 ck15a2、ck15a2 即主关系、偶极显式解满足 ODE）。
- 原阶段 4（1/5）改为阶段 5，原阶段 5（v2 Lean）改为阶段 6，其中偶极显式解并入新阶段 4。放上 dongxiv 改为在阶段 1–4 完成后。依赖图中 `ck15`、`dmag`、`dinv`、`ddecay`、`mass`、`cross0` 的目标改为 🔵。
- 采纳 Codex 的更正：Lean 原则上可以形式化有限阶展开与张量恒等式，缺的是工具与把大计算转成证书的工作量。

### lean/README.md 补“形式化了什么、没有形式化什么”

- 开头新增一节：已证的有限代数清单；不在 Lean 中的部分（矩阵计算靠阶段 2 的独立复算、分析论证与假设、二阶与精确解、量纲判断）；写论文时的准确措辞。

### 阶段 3 完成：Codex 复查通过，依赖图升级

- Codex 复查 `Statement.lean`：L1–L7、L9、L10 的陈述与论文相符（L7 允许任意 3×3 矩阵，比论文更强），复跑 `lean_gen.py` 得到逐字相同的 `Data.lean`，`check.sh` 通过。
- 按其三条意见：新增 `L8nz`（$M\ne0$ 时两行残差非零）与 `L8coef`（GW 五个印值与本文矩阵各不相同），共 23 条定理；L5 注明 11 条中 9 条为非零检验（盲算第 2、3 组输入全零）；`Statement.lean` 开头准确写明各项数据的来源（矩阵与七组输入来自盲算 JSON，表 5 输入、左零向量、文献印值由生成器按论文写入）。
- 依赖图：`null`、`master`、`mxfree`、`lor0`、`gauge3`、`eom1alg`、`Gcoef`、`GWcorr` 升为 ✅（`GWcorr` 限定为代数部分，本文值的正确性来自 `mat_Dg`）。`eom1` 上游现为：假设 3、文献 3、文中论证 16、独立复算 7、Lean 4，不再有只经我们自己程序算过的节点。

### 阶段 3 第 2–5 步：L1–L10 在 Lean 中证完

- `lean_gen.py` 从 `blind_results.json` 生成 `Data.lean`（矩阵、11 组纯规范输入：表 5 的 4 组与盲算 B4 的 7 组、GW 原印值），并断言未知块不含 $M,q$。
- `Statement.lean` 放 21 条陈述，证明分在 `Matrix.lean`（L1–L5）、`Motion.lean`（L6、L7、L10）、`Literature.lean`（L8、L9）。L1、L2 按计划不经过秩：$w_kU=0$、线性无关、任一左零向量是它们的显式组合。
- `./check.sh` 通过：编译零错误零警告，无自定义公理，21 条定理的 `#print axioms` 只有 `propext`、`Classical.choice`、`Quot.sound`。`numeric_check.py`（随机有理数，与 Lean 无关）通过。
- 待 Codex 复查陈述是否忠实于论文，之后升级依赖图。

### 阶段 3 第 1 步：搭建 lean/

- 在仓库根目录建 `lean/`，库名 `ChargedBH`，照 `geometry-research/lean` 的配置：Lean 与 Mathlib 均为 `v4.37.0-rc1`（Mathlib 提交 `31ce06e`），沿用已装的工具链；Mathlib 缓存用 APFS 克隆复制（约 19 秒，不重新下载），`.lake/` 不进仓库。
- 冒烟测试 `ChargedBH/Smoke.lean`（由 $-4Ma+4qE=0$ 推 $Ma=qE$）编译通过。
- 计划第 3 节改为 `lean/` 的位置、版本与结构（陈述与证明分开的 `Statement.lean`、`numeric_check.py`、`check.sh`）。

### 阶段 3（Lean）的计划写细

- 重写 docs/charged_bh_motion/verification/verif_plan.md 阶段 3：目标与边界；环境与版本（安装时记下 Lean 与 Mathlib 版本）；输入由 `lean_gen.py` 从 `blind_results.json` 自动生成；只用标准自动化；L1–L10 的精确陈述；项目结构；Codex 复查定理陈述；`#print axioms` 验收；步骤与风险。
- L1、L2 改为不经过“秩”：证明 $w_kU=0$、线性无关，并证明任一左零向量是它们的组合（显式系数），等价于秩为 5，避开 Mathlib 中由子式推秩的困难。
- L5 的输入写明两组：附录 A 表 5 的 4 个生成元与盲算 B4 的 7 组输入；L8 写明 GW 原印值与残差 $R^A$ 行 $Mc$、$R^F$ 行 $\tfrac12Mc$；L7、L10 写明前提与变量。删去“阶段 2 未完成时”的旧说明。

### 阶段 2 完成：Codex 比对，验收通过

- Codex 按 2.6 的协议比对并填写报告第 4、5 节，新增可复跑的比对脚本 `blind_compare.py`（CC 复跑：B1 135/135，B2 六组固定系数，B3 九行与 $w_1Q$，B4 七组规范输入在两份矩阵上残差为零）。
- 结果：B0 与 `eq:RN`、`eq:bgOM` 一致；B1 全部一致；B2 固定系数与自由度一致；B3 九行一致，两边的 $w_1$ 差 $w_2$，而 $w_2Q=0$，$w_1Q=-2q\,c_{00}E_x$ 一致；B5 与 `eq:dip-ode` 一致（盲算所用组合在 $q=0$ 退化，已写明）。没有需要裁决的差异。
- 依赖图：`RN`、`mat_Dg`、`mat_De`、`mat_U`、`mat_Mx`、`near1`、`w1s` 由 🟡 升为 🔵。`eom1` 上游现在只剩 `master`、`lor0`、`eom1alg` 三个 🟡，都由阶段 3 的 Lean 处理。计划进度表已更新。

### 阶段 2 第 4、5 步：盲算完成，访问审计干净

- 盲算方（全新子代理，仓库外目录，Maxima 5.50.0 + ctensor）约 13 分钟完成 B0–B5，B4 的 7 个生成元全部通过，8 处自行判断记在 notes。
- 访问审计：31 次工具调用全部是 Bash，路径只在盲算目录和 Maxima 安装目录内，无网络访问。
- 存档：`blind_results.json`、`blind_maxima_run.tar.gz`（全部源文件与日志）；我们一方的同格式结果 `blind_ours.json` 及导出脚本 `blind_ours_export.py`。报告 `docs/charged_bh_motion/verification/blind/verif_blind_report.md` 第 1–3 节已填，比对（第 4、5 节）交 Codex。

### 阶段 2 第 3 步：规格经 Codex 审查定稿

- Codex 审查：无泄露，各向同性半径关系式可保留，约定与论文一致。按其意见补两处：B3 各行按第 3 节规定的阶读取（时间奇的行取 $\bar t/\bar r^3$）；结果允许精确有理函数，并定义“$M$、$q$ 的一次阶”为 $(M,q)\mapsto\varepsilon(M,q)$、固定 $q/M$ 取 $\varepsilon$ 一次项（否则会误删 $q^2/M$ 项）。改正一处节号笔误，把“多项式”改为中性的“表达式”。
- 生成交付版（去掉论文出处注记），放在仓库之外的作业临时目录，交盲算方。

### 阶段 2 第 1、2 步：Maxima 试跑，规格草稿

- Maxima 5.50.0 已安装，ctensor 试跑通过：Schwarzschild 度规的 Ricci 张量全为零，RN 的 Ricci 分量正常给出。
- 起草 `docs/charged_bh_motion/verification/blind/verif_blind_spec.md`：工作规则（只用 Maxima ctensor，不读仓库、不联网）、约定、背景（只给 RN 原始形式与各向同性半径的定义）、$\ell=1$ 块的输入输出分解、B1–B5 的任务与 B3 中 $w_1$ 的归一化、JSON 输出格式。全文不含任何结果，每条约定注明论文出处，待 Codex 审查有无泄露。

### 阶段 2 方案按 Codex 意见修正三处

- 比对协议：纯规范检验只是必要条件，不再用它裁决哪份矩阵正确。差异先核对约定，仍不一致就报告具体元素和两边的检验结果，不验收、不采信任何一方，交作者决定。
- B2：只复算论文 §4.2 由大 $\bar r$ 矩阵方程求出的 $\bar r^0$ 系数，去掉视界正则条件（截断计算不能判断视界行为）。
- B3：$w_1$ 归一化规定为 $R^E$ 行权重为 1，写明 $s=-Q$ 的符号关系，并要求报告 $Q$ 在 9 行上的全部分量，使比对不依赖 $w_1$ 的选取。

### 阶段 2（盲重算）的详细方案

- 在 docs/charged_bh_motion/verification/verif_plan.md 中把阶段 2 写细：为什么要盲重算（三层可能的错误）、六个对象 B0–B5（B0–B3 比对，B4 自检，B5 交 Codex 对照）、工具 Maxima ctensor（退路为盲算方自写 SymPy，届时如实说明）、规格内容与“不写结果”的要求、盲算方在仓库外目录运行并做工具调用审计、Codex 的比对协议、交付物、验收、步骤与风险。作者同意此方案。

### 依赖图记账精度（Codex 第二次复查）

- `A_H` 不再依赖 `L_KN`：(H) 是额外假设，唯一性文献只是动机，移到“依据”栏。
- `eom1alg` 的依赖补全为 `master`、`data2`、`cconst`、`w1s`、`lor0`。
- `dipsol` 的 Lean 检验属阶段 5（v2，可选），统计与节点中注明 v1 发布时仍为 🟡。

### 依赖图按 Codex 复查修订

- 二阶拆成两条条件路径：`eom2vac`（真空，近区计算直接确立）与 `eom2ev`（一般电真空，以归属原则为前提），`eom2` 只是汇总。
- “Lean 已证”限定到代数引理：新增 `eom1alg`（L10 只证最后一步代入）、`Gcoef`（L9 只证系数比较）、`dipsol`（显式解满足方程）三个引理节点。`eom1`、`Gcorr`、`dmag`、`dinv`、`ddecay` 作为物理结论不因 Lean 升级。图例写明 ✅ 的含义。
- `RN`：计划改为盲 agent 独立给出完整的 `eq:RN` 与 `eq:bgOM`，规格中不给展开结果。
- `mxfree` 补上对数据列 `mat_Dg`、`mat_De` 的依赖。计划 L5 改为检验完整列组合 $\mathsf A d+\mathsf U u=0$。
- 位置订正：`A_H`、`L_KN`、`ordH` 在 §2.5，`conseq`、`ordmatch` 在 §2.4，`l0mass` 在附录 B.5。
- 现为 81 个节点。

### 依赖图改用 Graphviz 竖排

- Mermaid 图太小看不清，改用 Graphviz（brew 安装）生成竖排的 `docs/charged_bh_motion/verification/verif_blueprint.pdf`（矢量）和 `docs/charged_bh_motion/verification/verif_blueprint.png`（预览），Markdown 里嵌入预览、链接 PDF。
- 版面：按章节分块从上到下排，每块每行 4 个节点；节点写 id、中文短名、目标状态；只画传递约简后的边；对假设与文献的依赖不画箭头，写进节点的“依据”一行，避免长线交叉。

### 验证阶段 1：结论依赖图（docs/charged_bh_motion/verification/verif_blueprint.md）

- 76 个节点：假设 5、文献 9、文中论证 25、只有我们的程序算过 36、独立核算 1（左零空间，Codex 另算）。矩阵按四块列节点。正文全部公式标签都已覆盖。节点表加 Mermaid 依赖图，GitHub 直接渲染。
- 一阶主结果 `eom1` 上游 33 个节点，其中 10 个只有我们的程序算过，全部有升级计划。为此对计划增补两点：`RN` 由阶段 2 的盲 agent 顺带确认，阶段 3 增加 Lean 定理 L10（最后一步代入）。
- 二阶 `eom2` 上游有 16 个只有我们的程序算过的节点，计划不升级，理由写在图中。待 Codex 复查。

### 形式化验证计划（docs/charged_bh_motion/verification/verif_plan.md）

- 在 Claude Console 初稿基础上写成正式计划，分四个阶段（作者取消了冻结复跑的阶段 0，不把第一次物理形式化搞得太复杂）：1 结论依赖图；2 盲重算（矩阵、近区一阶解的 $\bar r^0$ 系数、源项 $w_1s$）；3 Lean 4 检验有限代数（L1–L9）；4 系数 1/5 的解析推导；5（v2）显式解的 Lean 检验。
- 按作者要求不新开文件夹：计划放在 docs/charged_bh_motion/verification/verif_plan.md，各阶段的交付物也写成 docs/ 下的文件；Lean 项目必须独立成目录，位置开工前再定。
- 相对初稿的修订：改正 L3 的陈述，L9 按附录 C.2 实际内容重写，按本机工具选定 Maxima+ctensor 作为独立工具链，盲 agent 的独立性用隔离目录加访问审计保证。

### Claude Console 最后意见

- 英文摘要：交叉耦合一句改为 “rules out any cross coupling of the body's own field with the background electric field, magnetic field, or acceleration”。
- 文献 [17] Zimmerman 2015、[19] LFW 2014a、[24] Moxon–Flanagan 2018、[33] Kozameh 等 2009、[59] Noumi–Wong 2026、[61] Ovcharenko–Podolský 2026：期刊、卷号、页码（文章号）、年份和 DOI 逐条与 INSPIRE 记录对照，全部一致（这些卷页此前已由 Crossref 按卷号和首页双重匹配确认）。

### 英文版全文通读后的修改（2026-11-29）

三个子代理分段通读英文全文（摘要到第 3 节、第 4–5 节、第 6–7 节与附录），逐条核实后修改。“首次推导”的说法按作者意见保持原样，不加限定。

- 适用范围（英文）：引言“首次推导”句、§4 开头与 §4.5 主结果、§4.8 末句写明 nonspinning；§4.7 斜体结论改为“对无自旋带电黑洞，由量纲、宇称和时间反演结构保证”（§4.3 已说明单靠宇称不够）；§5 开头斜体结论补上“一般电真空中依赖 P 规范的归属原则”；§5.1 “A charged black hole” 改为 “An RN black hole”；§5.5 磁场、含时情形写明是推断而非计算；“This shows” 改为 “This indicates”。
- 定义与引用（英文）：AB 在 §6.1 首次出现处定义；$B_0=1$ 改为“零阶时 $B=1$”；“AB's first-order treatment” 改为 test-body-limit treatment；§6.3 MP 极限一句重写并点明 $\Delta'$；§7 “the appendices” 改为 Appendix C，Gralla 补引用、时态改为 have explained，“Fewster [n]'s” 改写；附录 B 中指附录小节的 Sec. 改为 Appendix；附录 C 中 Gralla 单作者 Their 改为 His。
- 行文（英文，约 25 处）：摘要交叉耦合一句重排、补逗号；material matter、motion equation、两次 directly、Dencker 的 their、would、namely、double and、命令式改陈述、删去重复句、“Below/below Fig.” 改为 bottom panel、式 (cconst) 末尾改句号等。
- 中文同步四处：§4.7 加“对无自旋的带电黑洞”和“时间反演”；§6.1 定义“下称 AB”；“$B_0=1$”改为“零阶时 $B=1$”；“AB 在一阶上的做法”改为“在检验体极限下的做法”。
- 未改：子代理建议的全局记号改名（$\xi$、$E^0$、$f$、$\chi$、$D$、$\mu$、$X$）与加粗统一，中英两版原样一致，改动面大，保留。

### Codex 终审后的两处修正

- 图 2（ab_config）：示意图中 $\sigma_1^2$、$\sigma_2^2$ 的标注仍是旧式，改为 AB 定义 $m_1^2-e_1^2+2e_1\gamma$、$m_2^2-e_2^2-2e_2\gamma$，重新生成，中英两版共用。
- paper_en §3.1：“consists of …, come from …” 两处语法错误（上次把列表改段落时引入），拆成两句。

### 论文完成（2026-11-29）

- 中文版 paper_cn：摘要、正文七节、附录 A–D、三张图、八个表。第 1–7 节与附录经 Codex 逐节复核，所有指出的问题已订正或注明（附录 D 的复现链已修复）。
- 英文版 paper_en：摘要、目录、正文七节、附录 A–C，由 Codex 翻译，逐节核对公式、表格、标号、引用与中文一致。文献 66 篇，与中文版相同。
- 待选做：公开代码。
- 中文版日期改为 \today，摘要后加目录（链接黑色，目录后换页），与英文版一致。

### 英文摘要、目录、日期

- paper_en 加入摘要并修订五处：第一句写明 nonspinning；首次出现时定义 RN、MP；“首次”加 to our knowledge，并写明此前是处方或重整化假设；交叉耦合写明是背景电场、磁场和加速度；最后一句补上一阶检验限于静态、非极端时还剩一项、近极端结论限于静态检验体近似。中文摘要按作者要求不改。
- paper_en 在摘要后加目录（照 DM_review 的做法，目录后换页）。日期改为 \today。
- 目录的链接改为黑色（正文中的引用链接仍为蓝色）。

### 英文附录 C（Codex 译）

- paper_en 加入附录 C（文献中系数的订正）。7 个公式环境与中文一致，表 7 的 21 处数学式全同，并带 caption。GW 第 5 版与 2011 勘误的写法、三处 Gralla 2012 订正（量纲论证、$a_{22}$）都已带入。英文稿 51 页，无未定义引用。

### 附录标题与附录表格的 caption（中英）

- 附录的节标题显示为“附录 A 系数矩阵的推导”（中文，ctexset）和 “Appendix A: Derivation of the Coefficient Matrix”（英文），不再只有字母。
- 附录中的表格全部改为带 caption 和标号的 table 环境（中文 6 个，英文目前 4 个），引出句由“下表”“如下”改为“见表~\ref{…}”。

### 英文附录 A、B（Codex 译）

- paper_en 加入附录 A（系数矩阵的推导）和附录 B（近区计算的细节）。49 个公式环境与中文逐个一致，表格中的数学式 81 处全同，标号、文献、交叉引用一一对应。附录 B.1 的 $Q^X$ 订正与 B.6 的 $\ell=0$ 质量表均已带入。英文稿 49 页，只剩指向附录 C 的 1 处未定义引用。

### 收尾：失败时非零退出，PDF 书签

- ck2iii_gauge.py：出现非零变化或某个生成元无法用拟设表示时，以状态码 1 退出，便于自动复算识别失败。当前运行退出码为 0。
- 含公式或 \citet 的小节标题改用 \texorpdfstring（中文 3 处、英文 1 处），PDF 书签警告清零。

### 附录复核：修复规范检验的复现链

- Codex 复核附录 A–C 的公式均一致。附录 D 的问题：ck2iii_gauge.py 读 ckpt2_axi.pkl 的三阶记录，但该缓存会被 ckpt2_axi.py 其他参数组合的运行覆盖成只有一、二阶，于是 KeyError。
- 修复：ckpt2_axi.py 在 `--light` 时把结果另存为 ckpt2_axi_o3_light.pkl；ck2iii_gauge.py 改读这个文件，缺失时提示先运行 `ckpt2_axi.py --light`，并打印生成元数、条件数和检验结论。重新运行（约 5 分钟）后：12 个生成元、29 个三阶条件（2 个含 $a_2$）全部严格不变，与正文一致。
- level4_Q.py 的一阶残差诊断原先未代入 $R^2=x^2+y^2+z^2$，打印出两项 False。改为代入后化简，五项全部为 True。
- 附录 D 表注明 ckpt2_axi.py 须先以 `--light` 运行。

### 英文引言的节号引用；§7 局部力的限定（中英）

- paper_en 引言：“as we discuss later”“we compare it … below”换成 §5.6、§4.8 的节号引用；章节安排一段逐节写出第 2–7 节。
- §7（中英）：ZP 局部力“与物体的近区结构无关”改为“对无自旋的带电黑洞，近区结构不给它们增加任何贡献”，与 §4.7 一致。

### 英文第 6、7 节（Codex 译），文献补齐

- paper_en 加入第 6、7 节译文，今天对中文第 6、7 节的订正（$\sigma_k$、1/5 的数值性质、精细调节条件、结论的二阶限定）都已带入。
- 英文版文献表由 62 条补齐为 66 条，与中文版完全相同。少的 4 条（BiniGeralicoRuffini2008、KrtousZelnikov2020、LaHayePoisson2020、FerrellEardley1987）只在第 6、7 节被引用，此前英文稿未含这两节。

### 第 6、7 节按 Codex 复核订正（中文）

- §6.1：$\sigma_k$ 定义订正为 AB 的 $\sigma_1^2=m_1^2-e_1^2+2e_1\gamma$、$\sigma_2^2=m_2^2-e_2^2-2e_2\gamma$（脚本一直用的是正确形式，数值不受影响）。“$m_1$、$\ell$ 依赖坐标”改为只有 $\ell$ 依赖坐标，$m_1$ 是质量参数但不是检验体方程中的质量。注明 $R=\ell+m_2$ 是 $\varepsilon=0$ 时检验体所在处的半径。
- §6.3：式 (Deltap) 的 1/5 只有高精度数值外推（ab_rule3p_asym.py），“精确的有理数”改为“数值外推结果与下式一致”。
- §6.4：“静态自力进不了主导阶”补上“除非参数精细调节到检验体净力恰好为零”。
- §7：首段二阶结论补上一般电真空中以 P 规范归属原则为前提。“第五”改为：$B$ 是约定无关的不变量，一阶严格闭合，二阶在 MP 适配切分下于 MP 极限闭合，非极端时还剩一项未解释。

### 英文第 5 节（Codex 译）

- paper_en 加入第 5 节译文。公式 12 个与中文一致（只差句末标点），(eom2) 的方框改为两行完整句子。§5.3 质量论证、§5.5 节末限定、表 2 等最近的订正都已带入。
- 中文 §5.3：零源计算“在 $\bar r$ 的各个幂次上都为零”改为“在所检查的 $\bar r$ 各个幂次上都为零”，与英文和实际检查范围一致。

### §4.2 列表改为公式组与段落（中英）

- 电宇称部分：四条逐行结果改为一句说明加对齐的公式组。“近区一阶场的组成”：编号列表改为段落，用“第一部分……第二部分……其余两部分”串起。
- 小节标题缩短为“近区一阶解”，原标题的意思移入首句。英文为作者修改，补上总起句 “The first-order near-zone field has four parts.”。

### 英文第 4 节（Codex 译）与两处中英共同订正

- paper_en 加入第 4 节译文。公式与表格 12 个与中文逐个一致。补回“保留入射辐射不影响论证”半句和一处对式 (eom1) 的引用。
- 中英：Dencker 1982 是期刊论文，改为“Hörmander 的原书和 Dencker 的原文”。
- 中英：§4.7 删去“与物体是不是黑洞无关”（与 §3.5 无自旋带电黑洞的限定矛盾），改为“对无自旋的带电黑洞，近区结构不给这些系数增加任何贡献”。

### §5.3 质量通量论证补上系数识别

- 按 Codex 复核：mass_flux_identity.py 实际输出 $r^2G_{0r}=rk_2+g_1+k_1$，只含空间度规。脚本补算空间度规的 ADM 质量，得 $(g_1+k_1)/2$，由此 $g_1+k_1=2\dot M_{\rm ADM}$。脚本说明改为与输出一致，$k_2$（$\bar t\,\bar r^0$ 型）说明为渐近条件排除。
- 再按 Codex 建议：等式明确指 $n^iE_{0i}$ 中 $\bar r^{-2}$ 项的系数（$k_2$ 只出现在 $\bar r^{-1}$ 项），删去“$k_2$ 被渐近条件排除”一句，结论不再依赖它。
- 正文把“线性化 Bianchi 恒等式给出的质量守恒”改为“线性化的动量约束”，并写明它只依赖 $h_{ij}$ 中 $\bar t/\bar r$ 项、该系数是 ADM 质量变化率的两倍。

### 第 4、5 节按 Codex 复核订正（中文）

- 附录 B.1：原写“Maxwell 行为零”有误。重跑 level4_Q.py，$Q^A,Q^D,Q^E,Q^F$ 与正文一致，$Q^B=Q^C=0$，但 Maxwell 时间行 $Q^X\neq0$。已写出 $Q^X$，并说明它只决定 $H'$，不进入 $w_1$，一阶结论不变。
- §5.3 质量不变：原论证（“单极部分已并入 $M$”）是循环的。改为通量论证：$(0i)$ 分量 $\ell=0$ 部分是线性化质量守恒恒等式（mass_flux_identity.py），由一阶场乘积给出的源在各 $\bar r$ 幂次上为零（mass_flux_l0.py，含全部规范参数），对称性上只能由赝标量 $\boldsymbol E\cdot\boldsymbol B$ 给出。
- §5.5 节末总结：真空与一般电真空分开写，后者注明依赖 P 规范与归属原则。
- §5.4：$m=2$、$m=3$ 两条列表改为段落。
- 代码：ckpt15_l1_order3.py 删去把结果清空的 `sol3 = []` 及其后失效的分支（该分支打印的 “conditions: 1” 是行化简的人为产物）；正文式 (ck15) 由 ckpt15_analyse3.py 得到，已重跑确认，并补进附录 D 的表。附录 D 新增“质量不变”一行。

### 英文第 3 节（Codex 译）与格式统一

- paper_en 加入第 3 节译文。公式 17 个与中文逐个一致，纯规范检验与左零空间的算术已复核。
- 英文第 2 节的 “later/below” 改为 `\ref` 节号引用，与第 3 节一致。指向第 4 节及以后、附录的引用暂显示 “??”，等全文译完自动解决。
- 式 (14) 末尾逗号改为句号（中英）。“输入的分类”一段的两条列表改写成段落（中英）。

### 第 2 节两处小改（中英）

- paper_cn §2.5：自旋 $S=\lambda^2M\bar a$ 和四极 $O(\lambda^3)$ 的量级是按远区（未标度）单位，原写“近区里”有误。
- paper_en §2.6：补回“任意”，写成 “the body can be any small body, including a black hole”。

### 英文稿格式对齐暗物质综述，refs.bib 补 DOI

- paper_en 导言区照 DM_review：pdflatex + T1/lmodern/microtype，图注 `caption`（小号、粗体标签），删去未用的 float、enumitem。latexmkrc 对 paper_en 改用 pdflatex，paper_cn 仍为 xelatex。
- paper_en 参考文献改为 `\bibliography{refs}` + unsrtnat（数字编号，按出现顺序），引言加第 2 节共 50 条。
- refs.bib 69 条中 62 条补上 DOI：经 Crossref 检索，逐条要求卷号与首页（或文章号）都和已有条目一致才采用，JHEP、JCAP、Maxwell 1865 等单独核对。没有 DOI 的 7 条：Abraham 1905、Lorentz 1909、Hörmander 1985、Bunting 1983 博士论文、Nordström 1918、Papapetrou 1947、仅 arXiv 的 Chakraborty 等 2026。中英两版文献表都显示 DOI。

### 第 2 节按 Codex 复核改三处（第 2、3 节定稿）

- §2.1：Bianchi 恒等式给出的是 $4\pi\nabla^aT_{ab}=F_{bc}\nabla_aF^{ac}$，补上因子 $4\pi$。
- §2.2：常数标度 $g\to c^2g$、$F\to cF$ 下 $\nabla_bF^{ab}$ 乘以 $c^{-3}$（原写 $c^{-1}$）。
- §2.3 假设 (i)：区域改为 $r>\lambda\bar R$（与 GW 一致），说明联合光滑不包括 $(\lambda,r)=(0,0)$ 角点，$\lambda=0$ 背景另行光滑延拓到 $r=0$。

### 第 2、3 节按 Codex 审阅加四处澄清

- §2.2：首次出现 $\lambda M$ 处说明 $M$、$q$ 是近区黑洞的质量和电荷参数，不是整个时空的质量；荷质比写作 $\xi=|q|/M$，与引言一致。
- §3.1：质心条件只使近区背景（RN）本身的电偶极为零，外场诱导的偶极指向 §5.1 的计算。
- §3.5：主要结论限定为“对无自旋的带电黑洞，在决定一阶运动的那一块中”。
- §3.1：可解条件是解族存在的必要条件，不由近区渐近系数证明解的存在。

### 英文版引言（paper_en.tex）的修改

- 补上中文版已有的主张句（“We fill this gap. To our knowledge, this paper gives the first derivation…”），放在空缺段“…but not for the coupled system.”之后。
- 参考文献由写死的 `thebibliography` 改为 `\bibliography{refs}` + `unsrtnat`，与中文版共用 refs.bib；编译后 42 条，按出现顺序编号。
- 对正文的“below/later”暂时保留，全文翻译后换回交叉引用。摘要暂不译。

### 引言改回原文，只做局部校准

- 上一版重写压缩过度（丢了研究问题、二阶动机、电真空的新困难、次极端假设的理由等），按作者要求恢复原来的引言全文。
- 只保留几处校准：荷质比 $\xi\equiv|q|/M$；“两种辐射反作用”改为“两种自力”；空缺原因写成“一个可能的原因”；在空缺段末加一句主张（据我们所知首次从场方程推出耦合情形的一阶方程，并推进到二阶）；“运动方程和正则场一起得到”限定为一阶；注明运动结果针对无自旋（RN）；AB 可用构型是小黑洞加大裸奇点；范围声明写 $|q|>M$。

### 引言重写（按 Codex 审阅与作者的尺度）

- 结构改为：耦合问题及量级 → 一阶推导的空缺（ZP、LFW 的“正则场驱动”是处方或假设，GW、GHW 等只覆盖不耦合情形）→ “本文填补了这一空缺”与方法、一阶结果 → 二阶的推进与集中一段交代的验证范围 → 精确解检验（提前说明 AB 构型是小黑洞加大裸奇点）→ 精简的文献定位 → 假设与章节安排。
- 校准：荷质比写成 $|q|\le M$；“两种辐射反作用”改为“两种自力及其耦合”；空缺的原因标为“一个可能的原因”；“不需要物质”的限制只针对 GHW 与 HBF 从物质能量--动量出发的写法；说明运动结果针对无自旋（RN）；删去“正则场的定义一起得到”这一对二阶过强的说法；压缩自力史与天体物理动机。全部引用保留，无分号。

### 论文改名为 paper_cn.tex，清理旧文件

- `papers/paper.tex` 改名为 `papers/charged_bh_motion/paper_cn.tex`（git mv，保留历史），重新编译出 `papers/charged_bh_motion/paper_cn.pdf`（49 页，无错误、无溢出）。
- 删除旧的 `papers/paper.pdf`、全部 `paper.*` 编译中间文件，以及 `papers/archive/`（2026-11-24 的旧稿，git 历史中仍可取回）。
- README 与 calc.tex 中指向旧文件名的地方相应更新。`paper-notes.*` 是另一份推导笔记，未删除。

### 文献核对的补充修改

- 用 INSPIRE 按 arXiv 号逐条查实 Claude Console 未能确认的卷页号：Zimmerman 2015（PRD 92, 064040）、LFW 加速粒子（PRD 90, 024064）、Moxon--Flanagan（PRD 97, 105001）、Kozameh 等（GRG 41, 1139）、Noumi--Wong（JHEP 08, 033）、Ovcharenko--Podolsk\'y（PRD 114, 024068）均与稿子一致；Chakraborty 等的四位作者也一致。
- 改两条：KKR 2008 作者顺序为 Kozameh、Kreiss、Reula；Fewster 已发表于 J. Math. Anal. Appl. 562, 130685 (2026)。
- §6.1：Krtou\v s--Zelnikov 的构型改为“不带电的 Schwarzschild 大黑洞加带电小物体、由支杆维持”（对照原文摘要）。
- BGR 2008 “AB 解对裸奇点一方线性化后与其一阶解一致”：原文引言明确写明此结论见其附录，正文说法准确，无需改。

### 按审阅意见修改三处

- 摘要：“二阶在 MP 极限中严格闭合”加限定为“在 MP 适配的切分下于该极限中严格闭合”，与 §6.3 一致（该切分本由 MP 标定）。
- 引言：Pound 证明二阶沿光滑有效度规的测地线运动，Gralla 的方程与之相差一个依赖正则场定义的项（指向 §5.6），不再把两者并列为同一结论。
- §4.8：补充 FHI 的计阶（重新下载原文核对）：质量与电荷都记为一阶小量，运动方程算到三阶误差，二阶项都在所算阶次之内，方程中也出现了 $q^2$、$qM$ 型项，所以缺少 $M^2$ 型引力自力不是截断造成的。

### 论文摘要

- 中文摘要写入 paper.tex（abstract 环境，标题之后）：一段、不用分号，约 420 字。内容：问题与方法（同一线性方程、同一可解条件依次给出各阶运动）；一阶首次从场方程推出 DW 形式、近区不产生局部力；二阶诱导偶极为零、检验体形式，验证范围与 §5.5 一致；AB 不变量检验。不写有效质量与文献订正。

### 参考文献改为按出现顺序编号

- natbib 改为 `numbers,sort&compress`，文献格式改为 `unsrtnat`：正文按第一次引用的顺序编号 [1]、[2]……，文末按编号排列。`\citealt` 全部改为 `\citet`（数字模式下显示为“作者 [n]”）。作者–年份格式只用于另一篇暗物质综述，不用于本文。

### 引理 B 的依据与两条引文

- §4.1 引理：Hörmander、Dencker 原书读不到（付费墙），依据 Fewster 2025（arXiv:2503.12544，逐条转述 Dencker 的定义与定理）和 Sahlmann--Verch 2001（Rev. Math. Phys. 13, 1203）的整理，改写为：normally hyperbolic 方程组（主象征为实标量乘单位矩阵）满足 Dencker 定理的条件，偏振集沿零双特征线传播。原来“尚待核实”的规范一步补上论证：源是相对 $\gamma$ 的余法分布，波前集在余法丛中，对类时 $\gamma$ 与特征集不相交，推迟解出的规范矢量在 $\gamma$ 外光滑。正文如实说明依据的是二手整理；第 7 节相应措辞更新。
- Geroch--Traschen：APS 摘要明确写点粒子和弦不能由该类度规描述，正文无需改。
- Carter $g=2$：摘要未提，补引 Adamo--Newman 2014 综述，并注明 §5.1 独立给出 $g=2$。
- 新增条目 Fewster 2025、Sahlmann--Verch 2001、Adamo--Newman 2014（arXiv 核实）。`papers/charged_bh_motion/drafts/todo.md` 更新：只剩摘要、英文版、代码公开。

### 作者、$G\to0$ 极限、附录 D 放回

- 作者：Dong Zhang。
- 表 1 加“不计自身引力（$G\to0$）”一行，§4.5 补一段：恢复 $G$ 后 $h^{\rm R}$ 的源都带 $G$，$G\to0$ 时含 $h^{\rm R}$ 的三项消失、电磁正则场不再与度规耦合，只剩 $qf^{\rm R}_{i0}$，即 DeWitt--Brehme--Hobbs 自力的 Detweiler--Whiting 形式的线性化；平直时空中为 GHW 的结果。
- 按作者要求把附录 D“计算的实现”放回论文（代码仍未公开，末句为“可以向作者索取”）；表中 37 个脚本均确认存在。

### 论文清理

- 删去草稿状态框、目录、“投稿前必须完成的事项”一节、“题目与摘要（草稿）”一节，以及不再使用的 `rev` 环境和 `\status` 命令；日期改为 2026 年 11 月 28 日。
- 移出的内容没有丢：待办清单（按今天的状态更新）存为 `papers/charged_bh_motion/drafts/todo.md`，摘要要点存为 `papers/charged_bh_motion/drafts/abstract_notes.tex`。
- 导言加 `\emergencystretch`，消除全部 Overfull（此前几处 2--5pt 的行内公式溢出）。论文现为 48 页。
- 删除本轮在 /tmp 下的临时文件。

### 引言与第 2 节引文说法的原文核对

- 代理逐条对照原文核对 37 条说法：28 条准确，2 条只有通行引述（Geroch--Traschen、Carter 的 $g=2$），7 条已修改（关键几条亲自核对了原文）：
  - Geroch--Jang 之后让度规随 $\lambda$ 变化的是 Ehlers--Geroch 2004（新增条目，arXiv 核实），GW 的新意是尺寸与质量同比例趋零；
  - Kozameh 等：原文把引力能否稳定留作开放问题，不是“仍有 runaway 解”；KKR 2008 证明的是 Robinson--Trautman--Maxwell 特解不适定；
  - Lopes Costa 2010（补 arXiv:0912.0834）：不是“建立在 Mazur、Bunting 之上”，而是补全此前论证的缺口；MP 解已被非简并条件排除，去掉连通性得到的是 Weinstein 解族；
  - Gralla 2010 是由 Coulomb 场族取势的标度，再指出它正是不变标度；
  - 纯电磁情形从场方程推出只限平直时空（GHW）；
  - FHI“没有与 ZP 对照”改为“早于 ZP，也没有讨论引力自力”。

### 投稿前事项 3、4、5

- **引用元数据（3）**：正文引用的 61 篇逐条用 arXiv / Crossref 核对标题、第一作者、期刊卷页年；52 条自动通过，9 条人工判断（重音字母误报 3 条，老文献与书 6 条）均无问题。更新两条：Ovcharenko--Podolsk\'y 已发表于 Phys. Rev. D 114, 024068 (2026)；Harte--Blanco--Flanagan 为 Phys. Rev. Lett. 135, 151401 (2025)（Crossref 核实）。引言与第 2 节中引文说法的原文核对另行进行。
- **质量记号（4）**：引言和约定中的 $m$ 统一为 $M$（含 $\xi=q/M$、$qM$ 等）；§6.4 改用 §6.1 的记号（大源 $(m_2,e_2)$，小物体 $(\mu,e)$），拉氏量 \eqref{eq:r2L} 相应改写并用 sympy 重新核对。
- **calc.tex 的 $B_2$（5）**：$e_2=1.5$、$R=11$ 处 $B_2/e^2$ 原记 4.5443，更正为 4.4221（拟合阶数 3--6 一致，与同文 $e=0.5$ 时 $B_2=1.1055$ 换算一致）。

### 附录 D（计算的实现）暂时移出

- 按作者要求，等代码公开后再加入。原文完整保存在 `papers/charged_bh_motion/drafts/app_code.tex`（含环境、程序对照表、$\sqrt{-g}$ 截断错误的记录）；放回时把末句改为代码的公开地址，并核对脚本名。正文中无对它的引用。

### 插图调整：加概念图，删 $B_1$、$B_2$ 图

- 新图 1（§2.2）：远区与近区——(a) 背景中的世界线与粗细 $\sim\lambda$ 的物体，$t_0$ 处放大；(b) 近区坐标中的 RN 与均匀外场、加速度；下方写出重叠区 $\lambda\ll r\ll1$、双重 Taylor 展开和阶次对应。§2.2 正文加一段引出两种极限，§2.4“阶次的对应”引用此图。脚本 `fig_two_zones.py`。
- 删去原图 2（$B_1$、$B_2$ 随距离）：信息正文已有（$B_1$ 闭式与大距离极限），$B_2$ 用到的性质已在 MP 检验图中。脚本与 PDF 一并删除。
- 现在三张图：§2.2 概念图、§6.1 AB 构型、§6.3 MP 检验。

### 论文图 2、图 3

- 图 2（§6.1）：AB 不变量 $-B_1$（闭式）与 $B_2$（60 位数值展开）随 $R$ 的变化，$e_2/m_2=1.2,1.5,2$，双对数坐标，从 $R=10$ 画起避开 $R=e_2^2/m_2$ 的极点；脚本中断言 $B_1<0$、$B_2>0$，并用闭式核对数值的 $B_1$。正文补一句大距离极限 $B_1\to-e(e_2^2-m_2^2)/(e_2m_2^2)$。
- 图 3（§6.3，§6.4 引用）：MP 检验，$R=11$ 时 $|B_1|$、$|B_2|$ 线性趋零，朴素切分 $|\Delta|\to0.0049$，MP 适配切分 $|\Delta'|\propto(e_2-m_2)^2$；数据表 `papers/charged_bh_motion/figures/mp_check_data.txt` 一并输出，数值与 calc.tex 记录一致。
- 去掉“只用 ZP”的对照（定义未定）。图表计划一节删除。
- 发现：calc.tex 记录 $e_2=1.5$、$R=11$ 处 $B_2/e^2=4.5443$，而按正文定义（$e_1=\varepsilon e$）数值展开得 $4.42213$（拟合阶数 3--6 不变）；差别可能来自展开参数的不同取法，正文未用此数，待查。

### 图 1 改为全英文标注

- 图上文字一律用英文，由 matplotlib 调用 LaTeX 排版（Computer Modern），与正文公式字体一致；图题仍为中文。figcode/README 相应说明。

### 论文图 1（AB 平衡构型）

- 沿用 geometry-research 的做法：`papers/charged_bh_motion/figcode/` 中一图一个 matplotlib 脚本，输出 PDF 到 `papers/charged_bh_motion/figures/`，`\includegraphics` 引入；附 README。项目 `.venv` 中安装了 matplotlib。
- 图 1 放在 §6.1：(a) 小黑洞静止在 RN 裸奇点外，引力与电斥力平衡、无支杆，标出面积、电荷、表面引力与 $\mu$、$N$；(b) Weyl 坐标中小黑洞视界为长 $2\sigma_1$ 的棒，大源 $\sigma_2^2<0$，距离 $\ell$。

### 论文正文加入两张总结表

- 表 1（§4.5 带框方程之后）：一阶方程在真空不带电、真空带电、电真空不带电、一般四种情形下的自力形式与对应的已知结果；原来一句话的两个极限扩写为一段，说明真空背景中正则场即尾巴场。
- 表 2（§5.5“范围”）：二阶源项四类（物体自身一阶场、背景场乘一阶场、含时间导数的交叉项、只含背景的项）在平衡关系中的表现、确立方式和计算过的范围；替代原来的三条列表。
- 图表计划中删去这两项。

### 论文附录 C（文献订正）、D（计算的实现）写成正文

- 原提纲的 C、D 合并为附录 C“文献中系数的订正”，按内容指明位置、不引原文式号。写之前重新核对原文：Gralla 2012 渲染第 4--6 页读出印出的值，GW 确认为 arXiv v5 并渲染第 38--39 页读出矩阵与两个关系；重跑 `ckpt1_l2.py`、`ckpt1_a22.py`，结论不变。
  - GW：去掉自旋列、乘 $-\tfrac12$ 后 60 个系数中 5 个不同（表），纯规范检验判定；2011 年勘误未涉及；运动方程用到的三行无误。
  - Gralla 2012：$\ell=2$ 潮汐解的两个 $M^2$ 系数、一阶规范矢量缺因子 $M$（量纲与 $a_{21}$ 的比较）、$a_{22}$（方程唯一确定的分量与印出值不同，$i0$ 分量与原文自己的 RW 解矛盾，两种方法一致）；均不进入其运动方程。
- 附录 D“计算的实现”：环境（sympy 1.14 精确有理数、mpmath 60 位）、截断级数工具、结果与程序对照表、如实记录 $\sqrt{-g}$ 截断错误的发现与修正、代码暂不公开可向作者索取。
- 正文 §3.4 指向附录 C；草稿状态与投稿前事项更新。

### 论文附录 B（近区计算的细节）写成正文

- 与附录 A 同样的写法（说明—公式—结论，长式分行对齐，无溢出）。五小节：一阶源项的直接计算（$Q^A$–$Q^F$ 分量，$\tfrac23Q^D+Q^E=-2qc_{00}E_x$）；诱导偶极（扰动形式、磁宇称解空间、规范矢量与不变量的显式形式、$\kappa$ 与 $E$ 的关系、衰减解的降阶与部分分式）；真空带电的二阶近区计算（计阶、拟设、行化简、$\ell=2$ 潮汐解与已知解的对照）；一般电真空（交叉项的双线性计算与 $r^2$ 项关系；只含背景项 $X$ 的结构、12 个规范生成元的检验、MP 检验数值）；近区二阶 $\ell=0$ 响应（规范选择、方程与角向取迹、质量表）。
- $X$ 的显式表达式依赖背景数据的参数化，附录只给结构和 MP 检验的数值；正文相应改为“结构与 MP 检验的数值见附录”。正文中指向附录的几处改为具体小节的引用。

### 论文附录 A 重写：公式排版与文字说明

- 原版恒等式挤在一个 gather 里溢出 94pt，文字太少。重写：开头说明“每一列是什么、怎样读出系数”和两点简化的原因；Christoffel 符号三块 $G$、$C$、$X$ 各自的含义；恒等式改为每行一个的 align；未知列、数据列逐列先说扰动是什么、用哪个公式，再单独列出结果；$D^C$ 列的 $00$ 分量分步写出；电磁部分先讲应力再讲 Maxwell 方程三部分，电磁未知列用小表；合成处给出 $\mathcal R_{1a}$、$\mathcal R_{1b}$ 分项贡献表；纯规范检验以 $R^X$ 行为例说明抵消。附录内不再有溢出。
- §5.1 中 $I_1,I_2,I_3$ 改为分行对齐（原来溢出 6pt）。

### 论文附录 A（系数矩阵的推导）写成正文

- 线性化 Ricci 张量到 $O(M)$ 的分解（$\mathcal R_0$、$\mathcal R_{1a}$、$\mathcal R_{1b}$）与常用恒等式；未知列（平直算子，含 $H^D$/$H^F$ 相同、$H^E$ 为零的规范来源）；数据列（$O(M)$ 算子，$D^C$ 列写出全部步骤，得到与文献不同的 $-M$）；电磁部分（交叉 Maxwell 应力、Maxwell 方程的平直 / $O(M)$ / $O(q)$ 三部分）；合成与核对（两套独立程序、四个规范生成元的纯规范检验）。
- 重跑 `level2.py`（不作分解的直接计算），矩阵与正文逐项一致。正文 §3.3 加对附录 A 的引用；其余附录仍为提纲。

### 论文第 7 节：二阶表述与 GW 订正措辞

- 二阶新意改为与 §5.5 一致的强表述：首次推出、真空中由近区计算直接确立、电真空中背景场与物体自身场的全部交叉耦合（电场、磁场、加速度）由近区计算排除。
- GW 订正一句注明核对的是 arXiv 第 5 版，2011 年勘误（已读原文）订正了其他式子、未涉及该矩阵。

### 论文第 7 节开头写明新意

- 开头两段直接陈述本文的创新：第一次从 Einstein--Maxwell 场方程推出带电小黑洞在电真空中的一阶（把 DW 处方从假设变成推论，回答 LFW 指出的缺口）和二阶（据我们所知此前没有）运动方程；方法上的五点新做法（含电磁列与 Maxwell 行的系数矩阵及其检验和文献订正、微分同胚恒等式处理二次项、量纲与宇称证明近区不产生局部力、对 $M$、$q$ 精确的诱导偶极含加速度、AB 解的不变量表述与展开）。原来的“统一原理”一段移到其后；后文中与开头重复的新意陈述相应精简。

### 论文第 7 节改写为连贯的文字

- 去掉“一阶。”“二阶。”“哪些不是新的。”“开放问题。”等黑体段首和开放问题的条目列表，改成前后衔接的段落：从统一的原理到一阶、二阶，由二阶的约定依赖引出精确解检验，再说明哪些不是新的，最后三段讨论未解决的问题。

### 论文第 7 节（结论与讨论）写成正文

- 开头一段重述“一组方程加一条原理”：同一个可解条件关系在近区一、二、三阶分别给出零阶、一阶、二阶运动。
- 一阶、二阶、精确解检验与近极端极限各一段，新结果用“据我们所知”并注明归属（LFW 指出的缺口；Barack--Pound 综述；$\delta\mathcal E$ 项与 Gralla、Pound 的解释一致）；二阶结论写明检验范围。
- “哪些不是新的”与否定性结论的价值合为一段；开放问题七条（二阶奇异场的协变定义、AB 非极端剩余量（有效质量解释未获支持）、用 Ernst / Ovcharenko--Podolsk\'y 解检验 ZP 系数与 $\alpha=0$、推迟解引理、其余的块、近极端与准静态假设、长时间演化）。
- 原提纲中“与质量相当的带电双星研究（PN、PM、NR）一句带过”未写：需要先核实文献。范围声明只留在引言，避免重复。草稿状态框更新。

### 论文第 6 节定稿（按审阅意见三处修改）

- §6.4：改正物理说法。引力没有偶极辐射（质量偶极矩的二阶导数是总动量变化率，为零）；荷质比相同时电偶极矩正比于质量偶极矩，质心不动，电偶极辐射消失，领头辐射为电磁与引力四极。
- §6.2：补一句说明一阶时奇异场与背景 Taylor 项的乘积（如 $(\mu/r)x^ix^j$）在 $O(r)$ 阶是偶函数、只有 $\ell=0,2$，不产生光滑的 $\ell=1$ $r^1$ 项；二阶时 $(\mu/r)^2$ 的乘积才产生，这就是二阶歧义的来源。
- §6.4：$B_2$ 在 MP 点线性趋零补上多个距离的数值：$B_2/(e_2-m_2)\to2.904,\ 2.426,\ 2.206,\ 2.102$（$R=11,21,41,81$），大距离趋于 2（新脚本 `ab_B2_mp_slope.py`）。

### 有效质量的近区检验；论文第 6 节写成正文

- **近区二阶 $\ell=0$ 响应（calc.tex AB 收尾之后新增一段；脚本 `mass2_gauge.py`、`mass2_diag.py`、`mass2_solve.py`、`mass2_defs.py`）。** 一阶场取视界正则、大距离标准形式的规范（一阶度规对角，视界在 $r_+$）；二阶 $\ell=0$ 方程对 $M$、$q$ 精确，Laurent 解在视界正则（面积、电荷不变）。Hawking 质量与角平均 Misner--Sharp 质量的大距离常数项一致：$q/M=1/4,1/2,3/4,1$ 时为 $17/2048,\ 1/128,\ -159/2048,\ -3/8$（$E=1$）；$q=0$ 解析为零。与拟合式 $-\tfrac1{20}(M^2-q^2)^2/M$ 的符号和形式都不符，且 $q=M$ 时不为零（MP 中必须为零），所以它含有依赖约定的部分，不能识别为质量修正。结论：有效质量解释不成立，$\kappa=-\tfrac1{20}$ 未确认；正文不写。
- **第 6 节“精确解检验与近极端极限”写成正文**：AB 平衡解与不变量表述（$B$ 展开、$B_1$ 闭式）、与 BGR 2007/2008、Krtou\v s--Zelnikov 2020、LaHaye--Poisson 2020 的关系（据我们所知的措辞）；一阶检验（定位为“由正则场驱动”的旁证）；二阶的切分约定与 MP 检验、$\psi$ 变量切分、非极端剩余量 $(e_2^2-m_2^2)^2/5R^3$ 的含义作为开放问题；近极端极限（模空间加势力，静态自力在 MP 点线性消失，无新的主导阶结构）。
- 新增文献 BGR 2008、Krtou\v s--Zelnikov 2020、LaHaye--Poisson 2020（arXiv 元数据核对）。结论提纲的开放问题相应改写。

### 论文：第 6、7 节合并

- “近极端极限”并入第 6 节，作为最后一小节，节名改为“精确解检验与近极端极限”；后续编号减一。
- “视界弛豫可能破坏准静态假设”移到结论的开放问题，与 §2.6 中 $\xi\to1$ 的说法呼应；§2.5、§2.6 和引言计划句的引用相应更新。
- 有效质量效应暂不写入正文，待用近区二阶 $\ell=0$ 响应独立计算 $\kappa$。

### 论文第 5 节定稿：补极端情形的说明

- §5.1 写出 $I_1,I_2,I_3$ 的完整形式；极端时 $I_1\propto(q^2-M^2)$ 为零（$I_2$、$I_3$ 不为零），原因是外场解仍属 Majumdar--Papapetrou 族，$\sqrt{-g_{tt}}-A_t=1$ 逐点成立，在 $\delta A_t=0$ 的规范中 $H_0=0$。
- 极端时 $\alpha=0$：衰减解 $H_0=-r/[3(r-M)^3]$ 在简并视界处发散；MP 族内唯一的 $\ell=1$ 衰减模是平移，已被不变量扣除。

### 论文第 5 节（二阶运动）写成正文

- 结构与第 4 节平行：近区 $m=3$ 方程，同一个左零向量；节首点明三个新困难并先给结论（检验体在随世界线移动的正则场中运动；已检验范围内无与约定无关的新耦合力）。
- 5.1 诱导偶极为零（近区一阶解对 $M$、$q$ 精确）；5.2 P 规范与二阶世界线（移来段落融入，标记去掉）；5.3 协变论证与 (eom2)，前提状况分真空/电真空写明；5.4 真空带电的近区验证，$Ma_2=qe_2-MD^C_2$ 即主关系；5.5 一般电真空：交叉项为零，只含背景项依赖约定，范围写明（只算了静态轴对称纯电）；5.6 与 Gralla 定义的关系。
- 文献核查（代理读原文，关键处亲自核对）：带电二阶运动方程未见前人推导，引 Barack--Pound 综述中的空白；$\delta\mathcal E$ 项为定义之差已由 Gralla 2012、Pound 2017 指出，5.6 写成“一致”，新增的只是电真空中的完整修正项；RN 的 $\ell=2$ 潮汐解已知（Cardoso 等 2017；Rai--Santoni 2024），只作检验；电宇称 $\ell=1$ 响应写“未见文献在线性化 Einstein--Maxwell 中处理加速”。
- $\ell=2$ 检验：新脚本 `rn_l2_known_polar.py`、`rn_l2_known_axial.py` 由线性化方程定出已知解的电磁部分归一（偶宇称 $\delta A_t=-\tfrac12EQD/r$，与 Rai--Santoni 一致；奇宇称与 Cardoso 等一致），换到各向同性坐标后与我们的解逐项一致。
- 新增文献：Rai--Santoni 2024、Chakraborty 等 2026、Noumi--Wong 2026、Ovcharenko--Podolsk\'y 2026（亲自核对 arXiv:2602.15462 的存在、作者与内容）、Ernst 1976（Crossref 核对）。

### 论文：原第 5 节并入二阶运动

- “二阶的预备：诱导偶极为零”不再单独成节，改为二阶运动一节的第一小节（标签 sec:o-dipole 不变），说明它是近区一阶解对 $M$、$q$ 精确的形式（§4.2 只到一次）；后续各节编号减一。
- 引言计划句、§2.5 的引用、第 4 节结尾过渡相应改写。过渡段更正：诱导偶极属于近区一阶场（对 $M$、$q$ 精确），不是近区二阶场。

### 论文第 4 节去掉小结小节

- 删去 §4.9“本节的结果”（编号列表与节首、§4.5、§4.7 重复，文体也不一致）；第 4 节改以一段过渡收尾：一阶上耦合不改变运动方程的形式，二阶取决于近区三阶方程中 RN 对外场的响应，所以下一节先求诱导偶极。
- 原列表的四条并入第 9 节“主要结果（草稿）”的一阶条目，按推导顺序列出并注明各自所在小节。

### 论文第 4 节按审阅意见修改

- §4.1：推迟解一步写明依赖的引理（Lorenz 规范下齐次耦合方程组在 $\gamma$ 外光滑的分布处处光滑），给出证明概要，注明两处待核（传播定理的确切条件、能否化到 Lorenz 规范）；“不取入射辐射”写明是初始条件的选择。§2.6 相应处注明以该引理为前提。
- §4.2：分清规范参数（$H^E$、$H^D-H^F$，取值只为对应 Lorenz 规范）与非平凡的一致（$H^A$、$H^D+H^F$、$H'$、磁宇称系数）。
- §4.3：数据中只出现正则场，改为由奇异场展开结构（ZP 的耦合 Hadamard 表示）与宇称分类共同保证，不引 ZP 式号。
- §4.8：对照 FHI 原文核实后收紧措辞：“没有可与 MiSaTaQuWa 型引力自力对应的项”；$qM$ 项写明是用速度的无穷小 Lorentz 变换吸收；结构对应一句加“就我们所见”。
- 审阅意见中 (27) 补因子 2 一条已在此前提交中完成。

### 论文第 4 节（一阶运动）写成正文

- 按“延续第 2、3 节、不引入新原理”的方式写：取 $m=2$，分别算出主关系的两边（远区数据、源项），相等即运动方程。
- 小节：远区一阶场与检验体的答案（含移来的“远区扰动”“两种规范”，标记已去掉；推迟解由点源与 Lorenz 规范推出；奇异场 $r^0$ 项；检验体 Lorentz 力对 $\zeta$ 和 $(h,f)$ 的线性化）；近区一阶解（矩阵其余各行解出 $\bar r^0$ 响应，与远区奇异场逐项一致）；近区二阶数据；源项（微分同胚恒等式，$w_1s=2qc_{00}\boldsymbol E$）；运动方程；规范协变检验；与 ZP、LFW 的比较及“近区不产生局部力”；与 FHI 的比较；本节结果小结。
- 新结果在节首、各小节和节末反复点明。
- 检验体方程中自力四项（$qf_{i0}-\tfrac12qh_{00}E_i-Mh_{i0,0}+\tfrac12Mh_{00,i}$）用 sympy 重新核对：在加速 Fermi 坐标中直接线性化 Lorentz 力方程，零阶为零，一阶与之相同。
- FHI 比较依据原文（arXiv:0811.4020，只有 v1）：方法为单一展开加波前光滑条件，没有引力自力项，尾巴项含未定函数，$qM$ 项被速度重定义吸收；其 $q^2$ 乘背景场二次式的项与 ZP 中相应项的系数未在统一约定下比较。
- 原第 4 节中“二阶扰动”的两句移到第 6 节的移来段落中。

### 论文第 2、3 节定稿

- 去掉第 2、3 节（及引言中相应一句）的粗体，删掉 §3.1 的两处“移来”标记；第 4、6 节的移来标记保留，写这两节时再处理。
- 微分同胚恒等式补上因子 2：按逐阶展开的约定（$\mathcal Q$ 对称），交叉项是 $2\mathcal Q[\mathcal L_\xi G_0,G_2]=-\mathcal E^{(1)}[\mathcal L_\xi G_2]$。
- 近区背景到 $O(M,q)$ 的式子后注明 $\delta_{\alpha\beta}$ 是 Kronecker $\delta$。
- 核对了 GW 2011 年勘误（CQG 28, 159501）原文：它订正了非 Lorenz 规范下的运动公式、自旋项因子、附录中规范变换等，没有涉及近区 $\ell=1$ 系数矩阵。§3.4 改为指明我们核对的是 arXiv:0806.3293 第 5 版（2011 年 4 月修订），并说明勘误未涉及该矩阵；附录提纲中相应条目改为完成。

### 论文第 2 节改写（只留“方程加原理”）
- 节名改为“解族与假设”。§2.4 补上 (8) 的推导：由 (iii) 的双重 Taylor 展开代入近区坐标，λ=0 只剩 i=0 项；同一展开直接给出“阶次的对应”（近区 m 阶 r̄^{m−n} ↔ 远区 n 阶），并入 §2.4。
- 原 §2.6、§2.7 拆到第一次用到的地方：Fermi 坐标、背景势、近区展开、RN 展开、质心条件 → §3.1（γ 的加速度改为“此时未知，由 §3.3 零阶可解条件确定”）；远区扰动结构、两种规范 → 第 4 节开头；P 规范、奇异/正则场定义 → 第 6 节开头。“需要的阶数”与 §3.1 重复，删去。移来的段落前后有粗体标记，新增文字为粗体。

### 论文第 3 节改写（从场方程一路推下来）
- 新增 §3.1“近区的逐阶方程”：由 E[G]=0 与标度对称性推出近区逐阶方程 E^(1)[G^(m)]=源；按阶次对应把输入分成远区数据（n≤m−1）和未知齐次项（n≥m），可解条件即“解族存在”的推论；说明领头非平凡阶（1/r̄²、t̄/r̄³）和背景只需到 O(M,q)。
- §3.2：分解式改用一般对称张量 X（不再与 Q 混用），写出 ℓ=1 块的输入拟设（数据与齐次项的来源、ζ̈ 如何进入 D^C）和输出形式。
- §3.3：正文给出 9×15 系数矩阵并注明哪些是 GW 已有、哪些是本文新算；写出 4 个左零向量和非平凡关系 2MD^A−4MD^C+4qe=w₁s；零阶 Lorentz 力作为 m=1 的特例。
- §3.4 补具体的规范检验算例；§3.5、3.6 与新记号衔接。改动处在 pdf 中以粗体标出，待审阅。

## 2026-11-26

- calc.tex 标题由“一阶运动的近区推导”改为“带电小黑洞在电真空中的运动：一阶与二阶的近区推导及精确解检验”（内容已包括二阶与 AB 检验）。

### 论文第 3 节
- 引言第 2 段：第一次出现“电真空”处补定义。
- §3.4 结论后补一句：二阶情形不同，只含背景的局部项会出现，见第 6 节。
- `paper.tex` §3“近区方程的结构”写成正文：电真空的三个新特点；决定运动的那一块（对称分块、ℓ=1 电宇称分解、输入矢量）；系数矩阵与左零空间（Maxwell 行不给独立关系，非平凡组合不变、只多电磁源项；零阶 Lorentz 力也是可解条件，与 Gralla 2010 的 Bianchi 恒等式路线不同——已对照原文）；纯规范检验及其发现的文献错误；量纲与宇称论证（近区不产生不含数据的项）；微分同胚恒等式。原创部分逐处标明。

### 论文第 2 节
- §2.2 补引文：Geroch–Jang 1975（一族解描述小物体的思路，GW 自己指出的来源；Crossref 核对）、GW 2008 第 II 节（近区坐标与标度度规，已对照原文式 (11)），Gralla 2010 保留。
- §2.1 补写：两个场 g、A；场方程的两部分及其作用；为什么 Maxwell 方程要单独列出（Bianchi 恒等式只给 F·∇F=0）；名称 Einstein–Maxwell；E_ab、M^a 的定义与线性化算子的用途。
- `paper.tex` §2“解族假设与展开”写成正文：约定与场方程、解族与标度、三条极限假设（含规范光滑性与零磁荷）、直接推论、黑洞附加假设 (H)、远区与近区展开（加速 Fermi 坐标、阶次对应规则、所需阶数）、世界线修正与规范约定（质心、P 规范、奇异/正则场定义）、与已有框架比较（含 Gralla 2012 的假设，已对照原文）。旧稿 GW 原话改为自己的叙述。

### 论文引言
- 引言去重：GW 段只留结论，方法细节只在方法段讲一次；“耦合情形未从场方程推导”压成一句承接；“结构在二阶进入运动”只在二阶段讲；方法段合并“三个好处”与框架描述，删去重复的 GW/Gralla 来源句和精确解检验句；拆开误连的两段；ε 改为“按小黑洞的质量展开”；“also”改回“另见”。
- 引言：新增一段明确陈述问题（一阶、二阶各要回答什么）、框架（λ 标记的精确解族，远区/近区展开与匹配）和方法（偶极部分的可解条件给出运动方程；正则场的定义；精确解作约定无关的检验）；方法动机段相应删去重复的做法描述。
- 引言：方法动机扩写为两段——为什么点粒子模型不够（Geroch–Traschen；黑洞结构可能进入运动）；为什么用匹配渐近展开（不需物质、不需正规化、可逐阶推进）、电真空的新困难与次极端假设的理由。新增 Geroch–Traschen 1987（Crossref 核对）。
- 引言只写计划：删去“主要结果”列表和“定位”段，改为按节叙述要做的事（含与 FHI 比较、AB 检验的目的）与范围说明；原结果列表与定位段移入第 9 节“结论与讨论”作草稿。
- 引言：“本文用 GW 的方法处理这两个问题”改为用自己的话描述做法（精确解族、近区/远区匹配、运动方程作为近区可解条件）。
- 引言：删去“质量相当的带电双星……不在本文讨论范围内”；讨论一节提纲加入此项备用。
- 引言：FHI 与其他途径一段压缩为五句；保留 FHI 结果的要点并预告在一阶运动一节与之比较（提纲第 4 节加入此项）。
- 引言：FHI 段与“其他途径”段合并，段末说明这些工作没有做到的地方；“空缺”段改为“目前……已经……但还没有……”的写法，去掉生硬的过渡句。
- 引言：FHI 段去掉“与本文最接近”和“本文与它的区别”，只客观介绍；FHI 未完成之处移到“空缺”段；“方法与本文不同”改为“采用了不同的途径”。
- 引言：去掉全部英文原话引用（ZP、LFW 两处、Gralla 2010、FHI 两处），改为自己的叙述。
- 引言第 3 段：ZVPH 2013 的原话引用改为自己的叙述，去掉 δg2、δF2 记号。
- 引言第 3 段：Einstein–Maxwell 场加出处（Maxwell 1865、Einstein 1916），RN 解加出处（Reissner 1916、Nordström 1918）；前三条已用 Crossref 核对。
- 引言：ZP 介绍两句从第 2 段移到第 4 段开头，使第 3 段“这样的物体”紧接“同时带有质量和电荷”；措辞不变。
- 引言第 2 段：MiSaTaQuWa 句加极端质量比旋近的动机；耦合机制改写；单独两句介绍 ZP（多分量场、Hadamard Green 函数、局部项与尾巴积分、qm 混合项）；第 4 段删去与之重复的 ZP 描述。
- 引言：DeWitt–Brehme 句改写（尾巴项的含义；只考虑电荷、不含自身引力场；Hobbs 补上 Ricci 项，已对照 Poisson–Pound–Vega 2011 原文），并从“物体自身的引力”起另起一段。
- 引言第 1 段：保留开头两句，补一两句历史（Abraham、Lorentz、Dirac 1938、Eliezer 1943），经 DeWitt–Brehme/Hobbs 过渡到 MiSaTaQuWa；新增 4 条文献（Dirac、Eliezer 已用 Crossref 核对）。
- `papers/paper.tex` §1 引言写成正文：自力背景、带电小黑洞、ZP/LFW/Zimmerman 2015、GW 方法及二阶工作、FHI 2008、其他工作、空缺、二阶问题与静态平衡精确解、主要结果、定位、结构；加参考文献列表。
- 引文逐条对照原文核对（LFW、ZVPH、Gralla 2010、ZP、FHI、Burton–Osburn、BGR 2007、AB 2007 的原话或结论）；更正旧稿错误：Pound 2010 是一阶自洽展开（二阶是 Gralla 2012、Pound 2012/2017）；ZVPH 的原话针对 δg2、δF2。
- refs.bib：补全期刊信息（Gralla 2013 → PRD 87 104020，Moxon–Flanagan，LFW 2014a，Zimmerman 2015，Harte 2009 等），新增 GW 勘误、Pound 2012/2017、Barack–Pound、Bonnor 1993、BGR 2007、Majumdar、Papapetrou、Ferrell–Eardley。

### 论文提纲
- `papers/paper.tex` 改写为合并后单篇论文的提纲（按 calc.tex 第 9 章方案，9 节 + 附录，每节注明内容、calc.tex 出处、完成状态、旧稿可沿用部分；附图表计划与投稿前必做清单）。
- 旧稿移到 `papers/archive/paper_2026-11-24.{tex,pdf}`；不再单独保留 outline.tex。

### 检查点 2 结论
- 未定组合是零阶四次背景坐标变换作用在物体单极场上的规范方向；背景取 Fermi 规范后固定，读出 X = 6(M a2 − q e2) ≠ 0（E³、E·A、E·S 项）。
- MP 检验（`ck2iii_mp.py`、`ck2iii_Xmp.py`）：极端物体在极端 RN 背景中 X ≠ 0，而精确解处处平衡 ⇒ X 依赖奇异场约定。
- MP 适配约定（ψ 变量切分，`ck2iii_psi.py`）在 Fermi 与共形静态背景坐标下 MP 残差都不为零；近区处处共形平坦的规范在一般背景下二阶即不相容（`--isoall`）⇒ 近区方法给不出唯一的"多余力"。
- 阶次论证：时间导数交叉项不进入二阶；只含一阶数据的项同 1.5；磁场与时间依赖的只含背景项属同一类。
- 结论：电真空二阶方程仍是检验体在正则场中的形式；没有与约定无关的新耦合力；只含背景的局部项归属依赖二阶奇异场约定，可观测内容见 AB 的 B2（有效质量形式）。

### 检查点 2，(iii) 类（静态纯电）：结构化 ℓ=1 拟设
- `ck2iii_struct.py`：低阶沿用 ckpt2_axi 的解（f = 0），三阶改用结构化 ℓ=1 拟设并加 slot 0 背景 r³ 项后方程相容。
- a2 的关系含只含背景的项（E³、E×背景 r² 数据）和一阶远区场 r² 项的非光滑 ℓ=1 系数 a0k1、h00k1；近区方程只给出二者之间一个关系。
- 截断提到 ε⁴（`CK2_EPS=4`）后条件逐项不变：剩下的组合不能由近区确定，要由远区一阶奇异场在 O(r²) 的 ℓ=1 项确定（Hadamard 型展开）。在此之前不能判断背景项是相消还是留下新力。

### 检查点 2 近区验证，(iii) 类（静态轴对称纯电）：条件已算出，X 未读出
- `ckpt2_axi.py --light`：29 个三阶条件；含 a2 的条件中有 E³、E×∂E、E×曲率等只含背景的项和许多 slot-1 系数。
- `ck2iii_gauge.py`：12 个三阶 slot-1 规范生成元下所有 a2 条件严格不变（通过）；只有 g0、f1（即 1.5 的 r³ 规范）平移 a2、e2。
- `ck2iii_X.py`：加 1.5 约定的规范条件、用 ℓ=1 投影定义 a2、e2 后，仍有 22 个自由参数可吸收 a2，关系未读出。下一步改用 (ii) 类那种结构化 ℓ=1 拟设。
- 时间依赖部分未算。

### §9 论文方案：论文 I 与 II 合为一篇
- 题目草案：Motion of a small charged black hole in electrovacuum from matched asymptotic expansions: first-order derivation, second-order structure, and an exact-solution test。
- 十部分结构：引言、解族假设、近区方程结构、一阶运动、诱导偶极、二阶运动（含 (ii) 类近区验证）、精确解检验、近极端极限、讨论、附录（含 Gralla 2012 与 GW 2008 的订正）。
- 第 1–5 部分已完整；第 6–7 部分的表述须与已完成的验证范围一致（(iii) 类与时间依赖部分在进行中）。

### (a) Gralla–Wald 2008 式 (106)：规范无关核对完成
- 原文数值：arXiv v5（2011-04，最后一版）第 38 页渲染成图像读取，确认第一行 D^C 列为 0、最后一行为 (2, 0, 3M, −3M, 9M, …)。
- 变量定义（其式 98–105）与我们相同；其余 55 个系数乘 −1/2 后逐一相同。
- 纯规范扰动 ξ0 = t(c·x)（精确的线性化真空解）给出 D^A = 2c、D^C = c、K̇^B = −2Mc：代入其第一行得 Mc ≠ 0，代入其关系式 (107) 得 −4Mc ≠ 0；我们的矩阵全部满足。
- INSPIRE 记录有勘误 CQG 28, 159501 (2011)，v5 与之同年，很可能已并入；勘误正文未直接看到，写入论文前宜再确认。

### 检查点 2 近区验证，(ii) 类交叉项：X_(ii) = 0
- `ck2nz.py`：背景均匀场 (E_b, B_b, a0) × 一阶数据 (f, b, a1) 的双线性部分，三阶 ℓ=1 投影（两种宇称），RN 到 ε³。
- a2 的关系与检查点 1.5 完全相同：6M a2 − 6q e2 − (M²−q²)(h_E + 2h_F) = 0，不含双线性源项；双线性项只出现在 slot-1（远区一阶场 r² 项）的场方程关系中。
- 结论：背景均匀场（含磁场与加速度）与一阶正则场之间没有检验体方程以外的局部耦合力。

## 2026-11-25

### 检查点 2 近区验证：计划写入 calc.tex（§8 末，sec:L6ck2plan）
- 目标：电真空 P 规范中读出三阶 ℓ=1 可解条件 M a2 = q e2 − M D^C_2 + X，判断 X 能否全部归入奇异场或规范。
- X 分四类：(i) 二阶数据；(ii) 背景均匀场 × 一阶数据（交叉项，最可能出新项）；(iii) 只含背景；(iv) 检查点 1.5 回归。
- 步骤：一般结构化拟设（两种宇称、t̄ 项、log 项）；回归检验（1.5、静态轴对称、MP）；规范完全固定（Lorenz + 显式规范轨道）；按类计算 X；判断归属；逐步写入推送。

### §9 工作总览按审阅意见修改五处
- 一句话概括删去未确认的有效质量效应。
- 近极端结论改为"在静态和检验体近似下没有新的主导阶结构"；视界弛豫与绝热假设的问题列为未做（可能产生新结构）。
- A3 降为独立旁证（正则场直接取自精确解，不检验 ZP 系数）；新颖性待查 Bini–Geralico–Ruffini 2007。
- 论文 II 标明依赖检查点 2 的直接近区验证（含时间依赖与磁场）；§8.7 只是协变论证加修正项对照。
- Gralla–Wald 2008 式 (106) 的订正撤出论文方案，待规范无关核对与版本核对。

### calc.tex 新增一章：工作总览（结果、创新点、论文组织）
- 结果清单：一阶（情形 1–4）、诱导偶极为零、二阶（检查点 1、1.5、2）、AB 精确解检验、近极端极限、文献订正。
- 创新点分四类并注明强弱：A 新结果（耦合一阶方程的推导——最扎实；二阶形式与修正项；精确解自力检验；二阶有效质量效应——待确认）；B 已知结果的新推导；C 文献订正；D 否定性结论。并单列"哪些不是新的"。
- 论文方案：论文 I（耦合一阶推导，PRD，主结论已完整）；论文 II（二阶结构与精确解检验，取决于补充工作）。列出投稿前必须补的工作与审稿人可能的问题。
- 旧"总结与文献定位"中已过时的条目改为指向新一章。

### AB 收尾：规则 3′（在 MP 线性变量 ψ1 = 1/√H、ψ2 = Φ/√H 中分割）
- 规则在计算前写入并推送（6a7a3af）。
- MP 极限严格通过（Δ′ ∝ (e2−m2)²）。非极端剩余量大幅缩小：e2=1.5、R=11 时 Δ′ = 4.56e-4（原 0.0110）；lim R³Δ′ = (e2²−m2²)²/5 精确。
- 结构上等于有效质量梯度力：m_eff ≈ μ[1 − (1/20)(μ²−e²)(E²−a²)]，κ 在 −0.0466…−0.0491 之间，1/R 漂移。对应清单 (7) 的二阶质量定义，方程形式不变。
- 未定：E²−a² 组合的 O(m2/R) 修正；规则 3′ 在非极端时是否还有约定性残余。区分办法：直接算近区二阶 ℓ=0 响应，看是否给出 κ = −1/20。

### 检查点 2 结论：一般电真空中的二阶方程
- 规范协变论证对一般电真空成立：二阶运动 = 检验体在正则场（总场 − 随世界线移动的 P 规范奇异场）中的二阶微扰 Lorentz 力方程，不多出项。
- 换成 Gralla 型正则场时多出的项（`ck2_corrections.py`，规范数据 ∂ξ 全部消去，已核对）：δE_ik Z^k + a1_i Ż⁰ − a0_i (a1·Z) − (q/M)[Z^k ∂_k f^H_i0 + f^H_ik Ż^k]。q = 0 真空时回到 Gralla 的 δE Z。
- 未完成：含时间依赖与磁场时 P 规范二阶平衡的直接近区验证；二阶奇异场的显式内容（AB/MP 表明需包含奇异场 × 背景 Taylor 项的乘积）。

### 路线 2（近极端标度极限）验证：主导阶仍是检验体
- 检验体在近 MP 的 RN 中慢速运动（`r2_testbody.py`）：L = (m/2)U³v² − mM[ηM + (η−δ)ρ]/(ρ(ρ+M))，即模空间度规加 O(η, δ) 势力。
- AB：B1 ∝ (Q²−M²) 精确，B2 ∝ (Q−M)；静态自力在 MP 点线性消失，相对量级 ηε，总比检验体项高一阶。
- 运动部分：Ferrell–Eardley 模空间度规对质量解析，m² 项相对 O(m/M)（引文献，未独立重推）。
- 结论：近极端标度下主导阶方程是检验体模空间运动，自力与耦合只在下一阶出现；这一路线不给出形式上的新方程。下一步：检查点 2。

### 更正：Δ 不是新的二阶力，是奇异场规则 3 的假象（MP 检验）
- c3 = −(15e2⁴ − 155e2² + 32)/15（精确有理数）。
- MP 极限：精确解的 B1、B2 → 0（通过）；但 Δ 不趋于零（c3 → 108/15）。MP 中正则场就是背景场，Δ 必须为零，所以规则 3 错了：H = U⁻² 的 ε² 项中 (μ/r)² × 背景 Taylor 项的乘积形式上光滑，却属于奇异场。
- 收回"二阶局部耦合力"的判断。下一步：给出在 MP 中严格通过的奇异场规则，再用于非极端 AB。

### AB 检验：一阶闭合，二阶按事先写定的规则不闭合
- 一阶：精确解满足"检验体在正则场中静止"，误差 O(ε²)（`ab_first_num.py`）。
- 二阶规则在计算前写入 calc.tex 并推送（57d7b43）：γ = 视界棒中点，质量 = 面积–电荷质量 μ，光滑项全部归正则场。
- 结果：T/ε² 从 −0.0598（一阶 R）变为 Δ = +0.0110（二阶 R），不为零；Δ 准确到约 20 位，大距离 Δ ∝ e2 e²/R³，系数依赖 e2；闭式未知。
- 含义未定：可能是光滑项归属规则造成的（近区强制的光滑项本应属于奇异场），也可能是真正多出的二阶力。下一步用我们自己的近区解计算二阶强制光滑项来判别。

### 第 1 步：Alekseev–Belinski 平衡条件的规范无关展开
- 取原文平衡条件 (9)–(10)。两非极端黑洞不能平衡，对照构型为小带电黑洞加大 RN 裸奇点。
- 不变量：小黑洞视界面积（闭式 r+² = D²/(ℓ²−σ2²+γ²)）、电荷、表面引力（沿视界为常数，已核对）给出局部质量 μ 和红移 N；大源用总质量与总电荷。
- B = (e/μ)/(Bonnor 值) = 1 + B1 ε + B2 ε² + …；数值（`ab_numeric.py`）B0 = 1 精确复现 Bonnor，B1、B2 非零；解析展开（`ab_closed.py`）运行中。
- B2 是已知精确解的展开，不是新结果；它是检验我们二阶方程的规范无关靶子，需要 RN 中静止带电质量的二阶正则场才能比较。

### 检查点 2：三阶"阻碍"查明是 trunc.py 的截断错误，已修正
- `trunc.sqrt_minus_det` 原来只展开到 δ³；检查点 2 中一阶数据和背景曲率是 ε⁰，Maxwell 方程在 ε³λ³ 阶需要到 δ⁶ 的项。改为展开到截断阶数之和，并用精确展开核对。
- 修正后三阶方程相容。之前的 E=0 和 q=0 极限本来就不需要这些项，所以那时也相容。情形 4 和检查点 1.5 不受影响（1.5 已用新代码复算，结果逐项不变）。
- 一阶、二阶结论不变。三阶：单独的 a2 不是规范不变量（光滑三次规范矢量经 −L_ξ(M/r) 平移它），需要在一阶 r² 项上完全固定规范才能读出二阶平衡。下一步就做这件事。

### 情形 6 检查点 2（进行中）：静态轴对称电真空
- 协变论证对一般电真空同样成立；问题归结为近区是否在 P 规范的光滑 ℓ=1 r¹ 项中强制出现背景决定的项。
- `ckpt2_axi.py`：近区完整非线性到 λ³，RN 到 ε³，最一般轴对称拟设。一阶 `Ma = qE` 精确；二阶（一阶运动）在 P 规范中与检验体一致。
- 三阶：真空极限相容；E≠0 时无解，且阻碍与 a2、e2 无关。已排除截断、对数项、背景规范、二阶规范参数、t̄ 项。原因待定位，未下结论。

### 情形 6 检查点 1.5 完成：真空背景中带电黑洞的二阶运动 = 正则场中的检验体方程
- P 规范中近区一阶场为零，所以近区二、三阶是 RN 上的线性问题；`ckpt15_l1.py`（二阶 ℓ=1）、`ckpt15_l1_order3.py`、`ckpt15_analyse3.py`（三阶 ℓ=1），RN 到 ε²、方程到 ε³，两种宇称，全部分量。
- 二阶：唯一约束 `M a1 = q E`，到 ε³ 无修正；r⁰ 响应与情形 4 相同。
- 三阶：`6M a2 − 6q E2 + 6M ḣ_C + 6q ȧ_C − (M²−q²)(h_E+2h_F) = 0`。最后一项是 r³ 平直规范矢量造成的规范依赖（三项相消已核对），故 `M a2 = q e2 − M D^C_2`：与检验体条件相同，近区不产生局部项。
- ℓ=2（`ckpt15_l2.py`）：RN 潮汐响应的 q 修正（h00 的 M² 项变为 −3(M²+q²)/2，磁部分 −(M²−q²)/6，感应 ℓ=2 电磁场）；无约束。
- 规范论证推广到 Einstein–Maxwell：二阶运动是正则场中的二阶微扰 Lorentz 力方程，正则场 = 总场 − 随世界线移动的奇异场；Gralla 的 δE Z⁽¹⁾ 是两种正则场定义之差。
- 清单 (7)、(8)：M、q 到所需阶不变；诱导自旋要求近区一阶非零，故不进入二阶运动。
- 写入 `calc.tex` §8.4。下一步：检查点 2（一般电真空）。

### 情形 6 检查点 1 完成：a22 由方程确定；Gralla 印出的 (11)–(13)、(46)–(48) 不满足方程；δE Z⁽¹⁾ 修正项验证
- 方法改为正向检验（`ckpt1_a22.py`）：a20 r̄²+a21 r̄+a22 就是近区二阶场的静态 ℓ=2 部分，必须满足 Schwarzschild 上的线性化真空方程。
- 取 P 规范的 M⁰、M¹ 项，解出最一般的 M² 项：`(a00)22 = ½M²Enn`、`(ai0)22 = −⅙M² εnBn` 被唯一确定；ij 分量剩两个规范参数。
- 用近区二阶规范变换 `ḡ_P = ḡ_RW − L_ζ ḡ⁽⁰⁾`（ζ 即式 (29) 的 v 乘 M）构造，得到同一解族中的一个：`(aij)22 = M²(−3δEnn + 8nnEnn − 8n(iEj)n)`。
- 直接代入方程（与规范无关）：Gralla 印出的 (11)–(13) 和 (46)–(48) 都不成立。另外，(47) 的 i0 分量与 (12) 自相矛盾：规范矢量没有磁宇称部分，改变不了 i0。原"待核"由此落实为印出式子的问题。这些量都不进入其运动方程。
- 二阶运动：规范论证使运动精确地是 g^BG 中的测地线；h^R − h^BG = h^H，其 00 分量为 −δE xx；二阶测地线方程中的 ½Z⁽¹⁾ʲ∂ⱼ∂ᵢh₀₀ 恰好给出 +δE_ij Z⁽¹⁾ʲ，系数与符号同式 (104)。
- 结论写入 `calc.tex` §8：二阶仍是测地线形式（在 BG 场中精确成立）；换成正则场后只多出 δE Z⁽¹⁾，它取决于正则场在 r² 阶怎么取，不是新的局部力。
- 下一步：检查点 1.5（真空背景、带电黑洞）。

### 情形 6 检查点 1：a21 验证通过；a22 未吻合，排查中
- `a21`：Gralla 式 (31)–(33) 全部重现，前提是式 (29) 的规范矢量 v 乘以 M（原文印出的 v 无 M，量纲不对）。
- `a22`：`−L_v h` 给出 `(a00)22` 中的 `+2M²E nn`。要得到式 (46) 的 `−3M²`，RW 解的 M² 系数需为 −5，与我们的 −3/2、该文印出的 +3/2 都不符。有未计入的项，排查中。

### §8 清单与检查点按审阅意见修改
- Gralla 2012 式 (11)、(13) 的两处符号差异改记为"待核"：
  - 该文写明用 RW 规范，但它从 Schwarzschild 坐标换到各向同性坐标的过程待核实；
  - 检索未找到勘误（期刊版 PRD 85, 124011，`refs.bib` 已更新）；
  - 独立核对所用的潮汐解出处未核实。
- 清单加两条：
  - (7) 二阶中 M 的定义：单极修正、是否随时间变化；q 由 Gauss 定律守恒。
  - (8) 磁宇称与时间反演为奇的一块：外场是否诱导自旋，二阶力矩是否使自旋保持为零。
- 新增检查点 1.5：真空背景、带电黑洞的二阶（q²M、qM² 自耦合，最干净）；一般电真空移到最后。

### 情形 6 检查点 1（部分）：近区二阶 ℓ=2 解，发现 Gralla 2012 式 (11)、(13) 两处符号错误
- `ckpt1_l2.py`：在各向同性 Schwarzschild 上（到 M²），用待定系数直接解 RW 规范静态 ℓ=2，得唯一解。
- 与 Gralla 2012 式 (11)–(13) 对照：M⁰、M¹ 和 `g_i0` 全一致；但 `g_00` 的 M² 系数（我们 −3/2，该文 +3/2）和 `g_ij` 中 `n_i n_j` 的 M² 系数（我们 +4，该文 −4）相反。
- 独立核对：Schwarzschild 坐标的静态潮汐解 `h_tt = −E r² f²`（凭记忆，原文出处未核实）换到各向同性坐标，与我们一致。
- 写入 `calc.tex` §8 检查点 1。
- 下一步：`a21`、`a22`、二阶运动方程修正项。

### `calc.tex` 新增第 8 节：情形 6 二阶运动方程，第一步（方法与清单）
- 核实模板：Gralla 2012, "Second order gravitational self-force", arXiv:1203.3189（已下载到 references/，未提交）。
- 写出其方法的五步：远近区级数、P 规范（质心规范）、奇异/正则划分、运动由 BG 场决定、换成正则场加 δE_ij Z^(1) 修正。
- 推广到 Einstein–Maxwell 的清单（6 条）：
  - 背景有加速度；
  - 近区 λ⁰–λ³，λ¹ 即 §7.6 的唯一正则解，这正是 P 规范所需的"一阶质心"；
  - 规范；
  - 二阶位置；
  - 运动论证的推广；
  - 二阶奇异/正则场。
- 两个检查点和计算量估计。`refs.bib` 加 Gralla2012。42 页。

### 情形 5 试点完成：带电黑洞在均匀外场中的诱导偶极为零（`calc.tex` §7.6）
- 精确到 M、q（q ≤ M），RN 上静态 ℓ=1 两种宇称的线性化 Einstein–Maxwell 方程。
- 磁（奇宇称）：
  - Laurent 通解只有三个参数：外场 `w = (B/2)(r² − 3q²)`、`h0 = 2qBr`（有限多项式，无偶极）；转动坐标（规范）；Kerr–Newman 自旋模式（`μ = qJ/M`，`g = 2`，自由参数）。
  - 所以 `χ = 0`；与 Pereñiguez–Cardoso 在 ℓ ≥ 2 的结论一致，并延伸到 ℓ = 1。
- 电（偶宇称）：
  - 写出 ℓ=1 规范变换，构造三个规范不变量 `I1, I2, I3`（即 `a = K = 0` 规范中的 `H0, H2, h1`），平移自由度自动扣除。
  - 13 参数通解中只剩一个物理幅度，不变量是有限多项式，所以外加场与响应无歧义。
  - 化成单个 ODE `r²D H0'' + 2r(r²−q²) H0' − 2(r²−q²) H0 = 0`。第二解 `H0 = r∫dr/D²` 在大 r 处 ~ 1/r²（偶极），在视界发散（非极端 ~ 1/(r−r+) 加对数，极端 ~ (r−M)⁻³），被正则性排除。所以 `α = 0`。
- 结论：二阶中没有诱导偶极力，二阶大概率仍是 DW 形式。
- 新脚本：`l1_response.py`、`l1_solve.py`、`l1_gauge.py`、`l1_decaying.py`。40 页。
- 未做：Ernst 解的逐项对照（需要原文公式）。

### `calc.tex` 第 7 节重写：情形 5 = 二阶的关键问题（带电黑洞的诱导偶极），框架
- 方向调整：主线是运动方程，静止平衡解降为附带检验（节末一段注）。
- 新内容：
  - 一阶为何锁定为 DW 形式：局部数据规范内容只剩 `f^R`；物体只由单极刻画；近区不产生不含数据的项。这是归纳的论证，不是定理。
  - 二阶：纯引力二阶仍是有效度规测地线（Pound，出处待核），所以耦合二阶按"检验是否成立"立项。唯一有具体理由打破 DW 的是诱导多极：`α∇E²/2`、`∇(μ·B)`，按阶次正好在二阶进入。
  - 文献现状：Pereñiguez–Cardoso 2022 在四维 Love 数、磁化率为零，但偶宇称（标量扇区）没做，`ℓ=1` 只作为转动特例。带电黑洞在均匀电场中的耦合电偶极响应没有现成答案。
  - 试点的精确表述：RN 加均匀 E、B 加加速度，静态 `ℓ=1` 两种宇称，视界正则，读出 `1/r²` 项。偶极相对质心定义（`p − (q/M)d`），用规范不变量读出。
  - 方法、四项检验、判据（`α`、`χ` 是否为零决定是否做二阶）。
- `refs.bib` 加 PereniguezCardoso2022、CardosoEtAl2017。38 页。

### `calc.tex` 新增第 7 节：情形 5 框架（静止平衡与精确解检验）
- 目标：用 Alekseev–Belinski 精确解和 Bini–Geralico–Ruffini 闭式线性解，检验第 6 节运动方程加 ZP 正则场的具体数值，包括局部项和尾巴项。
- 已写出：
  - RN 背景中静止观者的零阶平衡 `M(M_B − Q_B²/r_0) = q Q_B √f`；极端情形 q = M 时在任意 r_0 平衡，即 Majumdar–Papapetrou。
  - 一阶平衡位移 `ζ^r = F_r / K`，`K = M R_0r0r − q ∂_r F_r0`；静态自力 `F_r = q f^R − ½ q h^R_00 E + ½ M h^R_00,r`。
  - 极端检验：`K = 0`，所以必须 `F_r = 0`；`11 − 2q²/M²` 项与尾巴项必须相消，检验不平凡。
  - 正则场用闭式静态解减去 ZP 奇异场，不需要 Green 函数积分。
  - 规范问题（闭式解不在 Lorenz 规范）的三种处理办法。
  - 参数定义：电荷用 Gauss 积分，质量（近区 RN 参数与 Komar 质量）、距离、背景参数在一阶上的对应。
  - 其他检验、文献检查清单、判据、步骤。
- 原第 7 节（总结）顺延为第 8 节。38 页。计算尚未开始。

### `calc.tex` 新增第 7 节：总结与文献定位
- 文献核查（本地 PDF + arXiv/期刊检索）：
  - GW 2008、GHW 2009：分别只有引力、只有电磁。
  - Gralla 2010/2013：Einstein–Maxwell，只到零阶。
  - ZP 2014、LFW 2014：耦合一阶结果，但运动方程是假设或处方。
  - Zimmerman 2015：点粒子 EFT。
  - Harte 2009、HBF 2025：一般框架，引力情形不计其他场，应用留待以后。
  - 没有找到用解族或匹配展开推出耦合一阶运动方程的工作。
- LFW 2014 结论原文明确把这一推导列为未完成的工作；第 7 节引用了原句。
- 第 7 节内容：四种情形的结果表、文献定位、推导中的新内容（可解条件即 Lorentz 力、微分同胚恒等式、近区无局部力、GW 式 (106) 订正）、尚未完成的部分。
- `refs.bib` 加 Zimmerman2015、Harte2009。35 页。

### `calc.tex` 第 6 节（情形 4：电真空背景，带电物体）完成：主线
- 结论：近区场方程推出的一阶运动方程是
  `M ζ̈_i = −M R_0i0j ζ^j + q(ζ^k ∂_k F_i0 + F_ij ζ̇^j) + q f^R_i0 − ½ q h^R_00 E_i − M h^R_i0,0 + ½ M h^R_00,i`，
  即 Lorentz 力方程的线性化加上 Detweiler–Whiting 正则场的自力，恰为 ZP 式 (8.2) 沿 γ 的线性化。ZP 把它作为处方采用，LFW 用另一种假设得到，这里从 Einstein–Maxwell 场方程推出。
- 推导步骤：
  - 加速 Fermi 坐标；Lorentz 力的线性化；远区奇异场的 r⁰ 项（由 ZP 的 Hadamard 系数逐项算出）。
  - 平移同时作用在度规、势和 dt 分量上，给出数据 `D^A`、`D^C`、`e = f^R + ζ·∂F + F ζ̇`；`v×B` 的两半分别来自 `E^0` 和 `E^C`。
  - 近区一阶：`ℓ=1` 方程就是情形 2 的矩阵（`D^A = −2a`，`e = E`）。非平凡组合给出 `Ma = qE`，即零阶运动是可解条件。解与远区奇异场在 Lorenz 规范下的 r⁰ 项逐项一致（`h_00 = 5qE·n` 等）。磁场部分：`h_0i = 2q(B×n)`。
  - 近区二阶：量纲和宇称论证表明，二次项中只有"常数 c 场 × 外场型一阶场"进入决定运动的块。微分同胚恒等式 `Q[L_ξ G_0, G_2] = −E^(1)[L_ξ G_2]` 把它化成矩阵的列，手算得 `W·Q = −2q c_00 E`。
  - 消元得上式；含 `a·ζ` 的项相消；`h_ij E` 与 ∇ 中的 Christoffel 项相消，与 ZP 形式一致。
- 检验（新脚本，全部通过）：
  - `level4_l1.py`：一般拟设直接求解，给出 `a = qE/M` 和同样的解。
  - `level4_Q.py`：完整 Einstein–Maxwell 直接计算二次项，`(2/3)Q^D + Q^E = −2q c_00 E`，恒等组合为零，与规范参数无关。
  - `level4_checks.py`：电–电、电–磁、磁–磁乘积为零。
  - `level4_regress.py`：情形 2 矩阵列重现。
  - `level4_gauge_l1.py`：一阶 1/r 规范项无影响。
  - `level4_monopole.py`：δM、δq 只修正零阶力。
  - `level4_gauge.py`：运动方程在任意远区规范变换下协变（改动 `−½q h_00 E` 的系数或加 `h_ij E` 项都会破坏协变）。
- 新增 `code/trunc.py`（多元截断级数，完整 Einstein–Maxwell）。33 页。
- 还欠：
  - 时间反演为奇的块和磁宇称（自旋）部分；
  - 正则场局部项（`11 − 2q²/M²`、`5/3` 等）的独立推导，现在取自 ZP；
  - Ernst 精确解检验；
  - 论文正文按此结果更新。

### `calc.tex` 第 5 节（情形 3：电真空背景，不带电物体）完成
- 原来只有结构分析。现在写出完整推导：
  - 远区：Fermi 坐标中的背景势；推迟场分成奇异场和正则场。由 ZP 的奇异场协变展开读出：`h^S` 没有 r⁰ 项，O(r) 项是 x 的偶函数；`a^S` 有 r⁰、ℓ=1 项 `a^{S α} = −M F_{αc} n^c`。
  - 近区：背景场在近区一阶出现。一阶势是 Schwarzschild 上的均匀场静态解 `A_0 = (1−M/2r)² E·x`，`A_i = ½ψ⁴ (B×x)_i`：电场部分手推，磁场部分引 Wald 1974。它的 O(M) 项与远区奇异场的 r⁰ 项一致（两边独立算出）。
  - 近区二阶：q=0 时线性化电磁应力为零，Einstein 方程的算子与情形 1 相同，只多出已知源 `T^(2)`。Maxwell 方程不含 `g^(2)`，与运动无关。
  - 时间反演分两块。块 I（决定运动）中没有新的项：`T^(2)_00`、`T^(2)_ij` 只含 EE、BB，是偶函数，没有电宇称 ℓ=1；奇异场的 O(r) 项也没有。所以 `M ζ̈ = M(−Rζ − h^R_{i0,0} + ½ h^R_{00,i})`，即从场方程推出了 ZP 的 Detweiler–Whiting 假设。
  - 块 II：`T^(2)_0i` 的 ℓ=1 部分已逐阶给出（∝ E×B，到 M²/r²）。这一块不含 ζ，也不含远区数据，不影响运动。
  - 比较：代入 ZP 的正则场局部项，得 `(5/3) M² (E×B)_i`，与 ZP 取 q→0 一致。其中 2 来自 `h^R_{i0,0}`，−1/3 来自 `h^R_{00,i}`。
- 新增 `code/level3_detail.py`（约 3 秒）：
  - 验证精确解满足 Maxwell 方程；
  - 验证 O(M) 项与奇异场一致；
  - 验证 `T^(2)` 的 EE/BB/EB 结构和宇称，以及文中各分量公式；
  - 给出块 II 的 ℓ=1 系数。
- `refs.bib` 加 Wald1974。24 页。
- 还欠：
  - 块 II 在 1/r² 阶的自洽性（检验奇异场的 O(M²) 结构）；
  - ZP 正则场局部项（`(1/3) M R_{0i}`、`4M V̄`）的独立推导，现在直接引用。

---

## 2026-11-24

### `calc.tex` 第 4 节（情形 2）展开成逐列推导
- 原来只有阶次估计和"直接计算给出下表"。现在写出全部中间步骤：
  - 阶次分析：二阶方程右边（一阶近区场的二次项，含电磁应力）逐项估计；左边新出现的项（Einstein 方程的电磁源；Maxwell 方程的平直、O(M)、O(q) 三部分）逐一说明哪些进入 1/r² 和 t/r³ 阶。
  - 需要的公式：Coulomb 场各分量；电磁源的线性化及其纯电场形式（交叉能量密度、交叉 Maxwell 应力）；Maxwell 算子的三部分各写成显式分量。
  - 逐列手推：`E^0`、`E^C` 列（均匀尾巴电场，只以 `e = E^0 − E^C` 进入）；`D` 各列在 Maxwell 方程中的 O(q) 项；`H'`、`K̇'^B`、`K̇'^C` 列。
  - 规范检验：写出微分同胚作用在 Coulomb 势上产生的 `H'`、`K̇'^C`，逐行代入。
  - 消元：说明 Maxwell 方程只确定 `H'` 和 `K̇'^B + K̇'^C`，不约束远区数据；Einstein 方程的零空间与情形 1 相同，电磁源只修改那一个非平凡关系，情形 1 的恒等组合仍为恒等式。指出系数 1 来自 Coulomb 场与尾巴场的交叉 Maxwell 应力。
- 新增 `code/level2_detail.py`：直接展开 `sqrt(-g) g g F` 和完整应力张量（不用文中的线性化公式），逐列核对，全部一致（约 5 秒）。
- 20 页。

### `calc.tex` 第 3 节（情形 1）展开成逐列推导
- 原来是"直接计算给出矩阵"。现在写出全部中间步骤：
  - 阶次分析：二阶方程右边五类项逐一估计；左边五类输入各经哪一阶算子进入；说明为什么 `D` 列全正比于 `M`、`H` 和 `K̇` 列与 `M` 无关，背景只需保留到 O(M)。
  - 线性化 Ricci 张量到 O(M) 的显式公式：平直部分 `R0`，O(M) 部分拆成 `R1a`（Mε 阶 Christoffel 的导数）和 `R1b`（ΓΓ 交叉项）。
  - 常用恒等式；`H`、`K̇` 各列用平直算子逐列手推；`D^A`、`D^C`、`D^E`、`D^F` 各列写出 Christoffel 符号和 `R1a`、`R1b` 的每一项。`D^C` 列（GW 排印错误所在）写出全部步骤：`R_00 = M(3 − 4) D^C·n / r²`。
  - 汇总表（每列每部分的贡献），合成矩阵；矩阵改用不带 `−1/2` 的归一化。
  - 规范检验逐行代入；消元逐步写出，并验证 (A)、(F) 只给出恒等关系。
- 新增 `code/level1_detail.py`：按文中公式独立实现，逐列、逐部分核对手推结果，全部一致（约 15 秒）。
- 16 页。

### `calc.tex` 第 2 节补出处
- 远区展开中的式子原来直接写出，没有来源。现在逐个交代：Fermi 坐标中的背景度规写出显式形式，引 Manasse–Misner 1963；一阶扰动写成点源推迟解的积分，尾巴部分写成 MiSaTaQuWa、DeWitt–Brehme 的尾巴积分，引 Poisson–Pound–Vega 2011；近线展开中各项（领头项、O(r⁰) 正比于加速度、O(r) 曲率项）说明来自 Hadamard 分解；近区背景写出 Reissner–Nordström 各向同性坐标的精确形式再展开（展开已用 sympy 核对）；线性化 Maxwell 方程、应力张量的线性化指向论文第 3 节和附录 A。
- `papers/charged_bh_motion/refs.bib` 新增 ManasseMisner1963、PoissonPoundVega2011。

### `calc.tex` 改写成连贯推导
- 原稿逐处写"按 GW 式 (98)""代入 GW 式 (109)"等，依赖外文献的式子编号，不像正式论文。参照 GW 第 VI 节自身的写法重写：第 2 节在文中写出远区展开、近区展开、平移、远区数据 `D`、`E` 的定义及其 ℓ = 1 分解；第 3、4 节从这些定义出发推出矩阵、消元，再代回定义得到运动方程。外文献只在比较结果时引用（用 natbib 引 `papers/charged_bh_motion/refs.bib`）。GW 矩阵的排印错误放在第 3 节末的一条"注"里。
- "级"改称"情形"；代码、脚本、用时移到附录 A。内容和结论不变。9 页。

### 第 3 级计划的一处修正
- 原计划第 1 步"在 γ 附近自己解局部方程"不可行：`h` 中 O(r) 阶的 ℓ = 1 项（形如 `M S·x`，S ∝ E×B）对 x 线性且光滑，和尾巴项形式相同，局部方程分不开两者。分法由 Hadamard Green 函数决定，所以第 1 步改为从 ZP 导入：ZP 式 (8.9)、(8.11) 已在 Fermi 坐标中给出正则势到 O(s)，(8.18)、(8.19) 给出奇异部分，(8.4) 给出 Hadamard 系数。PDF 文字层排版混乱，要对照原文图片转录。
- 提交：`92bb637`

### 第 2 级结果写进论文；第 3 级规划
- 论文第 4.5 节（新）"已完成的部分：背景不带电"：写入第 1 级（复现 GW，指出式 (106) 的两行笔误）和第 2 级（`F = 0` 时命题成立）。摘要、首页状态框、讨论节同步更新。论文 17 页。
- `calc.tex` 第 4 节：第 3 级（`q = 0`，`F ≠ 0`）的分析和计划，尚未开始计算。两点新困难：
  1. 背景磁场在时间反演下为奇，目标局部项沿坡印廷矢量方向，GW 按时间宇称分块的做法不再适用；
  2. 远区一阶场有由耦合确定的 ℓ = 1 局部项（形如 `M F n`、`M F² r`），要先求 γ 附近的局部解。

### 验证计算第 2 级通过：背景不带电时，带电物体的一阶运动只由正则场驱动
- 2a（解析部分，`calc.tex` 第 3 节）：写出第 2 级的远区、近区展开，逐项估计哪些乘积进入 ℓ = 1、1/r² 阶。进入的新项有三类：Einstein 方程中 Coulomb 场与尾巴电场的交叉应力；Maxwell 方程中度规扰动作用在 Coulomb 场上的项；尾巴场在背景度规中的散度。
- 2b（`code/level2.py`，约 19 分钟）：Einstein 6 行加 Maxwell 3 行，共 15 列（6 列已知、9 列未知齐次项）。
  - Einstein 各行的度规系数与第 1 级相同；电磁源只通过尾巴电场 `E^C − E^0` 进入，符合规范不变性。
  - 4 个规范模式全部落在零空间：3 个微分同胚同时作用在度规和 Coulomb 势上，另加 1 个电磁规范（`code/gauge_test2.py`）。
  - 消去全部未知项后只剩一个关系：`−M D^A + 2M D^C + 2q (E^C − E^0) = 0`。即运动方程在 GW 的基础上恰好多出 `q f^tail_{i0}`（尾巴电场的洛伦兹力，系数为 1），没有别的项。也就是"MiSaTaQuWa 加 DeWitt–Brehme 尾巴力"。
- 意义：这是第一个新推导的结果，即背景不带电时，"只由正则场驱动"由场方程推出。
- 提交：`0eeb331`

### GW 勘误；补查新颖性，发现漏引的 Futamase–Hogan–Itoh 2008
- GW 勘误：没有找到。本地的 arXiv v5（2011-04-29，最终版）中式 (106) 的错仍在；期刊版是否有勘误未能确认。
- 新颖性补查：在 INSPIRE 上检索引用 GW 2008、GHW 2009、Gralla 2010 的论文。找到 Futamase–Hogan–Itoh 2008（PRD 78, 104014），是最接近的前人工作，11-18 的核查漏掉了它。
  - 他们从 Einstein–Maxwell 真空方程推出外场中小带电黑洞的运动方程，不出现发散；但依赖对展开形式的具体假设（Bondi 型零坐标），尾巴项含未定函数，看不到引力自力项，背景场为零时尾巴消失，没有与 ZP 对照。
  - 已写入论文引言，"空缺"的表述随之收窄；`docs/charged_bh_motion/problem.md` 补了说明。
  - 第 2 级（背景不带电、物体带电）：FHI 的结果在这一情形只剩 ALD 项，没有尾巴，所以第 2 级的完整推导仍然没有人做过。
- 新增待办：把 FHI 式 (3.73)、(3.74) 与 ZP 方程放到统一约定下逐项对照。

### 归档旧的 TODO
- 根目录的 `TODO.md`（从未进 git）是 2026-09 笔记线的待办，主线转向后已不适用。移到 `docs/charged_bh_motion/archive/todo-2026-09-notes-line.md` 并加了归档说明；其中附录 A.3 的核对仍是开放问题，笔记线恢复时从这里接着做。

### 验证计算第 1 级：复现 GW，并发现 GW 式 (106) 两行有误
- 新建 `derivations/p1/calc.tex`（验证计算工作文档）和 `derivations/p1/code/`（sympy 代码；共用工具 `series.py`）。
- 第 1 级（真空，`q = 0`，`F = 0`）：算出近区 ℓ = 1 线性化 Ricci 矩阵，对应 GW 式 (106)，去掉自旋列。
  - 60 个系数里 55 个与 GW 相同；`R^A` 行 1 个、`R^F` 行 4 个不同。GW 原文那一页已渲染成图片核对过，转录无误。
  - 独立检验：(a) 不截断的完整 Ricci 计算；(b) 三个纯规范扰动。我们的矩阵全部通过；GW 的矩阵恰好在这两行不通过。结论：GW 式 (106) 的 `R^A`、`R^F` 两行有误。
  - 运动方程所用的关系 GW 式 (108)，即 `−M D^A + 2M D^C = 0`，被复现；它只用到 `R^B`、`R^D`、`R^E` 三行，不受影响。GW 式 (107) 由正确的矩阵推不出来，GW 自己也说它不约束运动。
- 待办：查 GW 期刊版或勘误是否已改正式 (106)。
- 提交：`58b6fd3`

### 论文可以用默认设置编译
- `paper.tex` 用 `ctexart`，只能用 xelatex 编译；编辑器默认的 pdflatex 会报错。加了 `% !TEX program = xelatex` 和 `papers/charged_bh_motion/latexmkrc`。
- 提交：`caf78c5`

### 论文转为 LaTeX，补齐第 3–6 节
- `papers/paper.tex` → `papers/paper.pdf`（16 页）。原来的 `00-positioning.md`、`01-assumptions.md` 已并入并删除。
- 新内容：
  - 第 3 节：零阶运动（复现 Gralla 2010、2013），一阶远区方程组，推迟解。
  - 第 4 节：一阶运动的定义，质心与电荷中心，主命题（待证），完成证明所需的 6 步计算。
  - 第 5 节：在 ZP 方程上做极限检验。
  - 第 6 节：讨论。附录：恒等式推导。
- 发现：
  1. 引理 A（分布源只有 δ³）不用新证：Gralla 2010 第 IV 节式 (48)、(49) 已对 Einstein–Maxwell 做过。
  2. "取 `q → 0` 回到 GW"的说法不对：背景带电时还剩局部项 `(5/3) M² F F`，已用 ZP 式 (8.14) 和 (8.16) 两种方式核算一致。只有背景也不带电时才回到 GW。
  3. 在假设 (H) 下，质心与电荷中心在一阶重合：Kerr–Newman 解关于赤道面反射对称且轴对称，同一个平移可同时消去质量偶极和电偶极。
- 仍待核：引理 B（奇异性传播定理的出处和条件），Simon 1984 的多极矩定义，唯一性定理的条件，`G → 0` 极限中各项的归属。均列在 PDF 首页。
- 提交：`9f87c8c`、`138ebc3`

### 引言修订，第 2 节"假设"初稿
- 按评审意见修改引言：列出尚未兑现的声称；改正对 GHW 的描述；"只能是黑洞"改为"具有正则视界的黑洞"；"同一量级"改为"比值为 ξ²"；Schwarzschild 解耦的论证写清楚。
- 第 2 节：三条极限假设用势表述，补上电磁规范的光滑性要求和零磁荷条件；黑洞附加假设 (H)，并说明唯一性定理只作动机。
- 提交：`048ed61`。随后几次提交修复 GitHub 上的公式渲染：`bfe1bd8` 改坏了，`4c203b2` 回滚，`65154a7`、`1bb5cd1` 只修出问题的那一段。

## 2026-11-23

### 论文定位，改写成引言
- `papers/00-positioning.md`：先写成纲要（`94d246f`），再改写成引言体（`ffdaae5`）。
- 核实：ZP 式 (1.1)、(8.16) 在背景 `F = 0` 时耦合项全部消失，一阶自动解耦。

## 2026-11-19

### P1 推导草稿 C0、C1
- `derivations/p1/c0-assumptions.md`：三条假设在 Einstein–Maxwell 下的写法，以及附加假设 (H)。
- `derivations/p1/c1-zeroth-order.md`：零阶洛伦兹力，一阶远区方程组。`check_c1_identities.py` 的三项检验通过。
- 提交：`23478bf`

## 2026-11-18

### 问题陈述与新颖性核查
- `docs/charged_bh_motion/problem.md`：主线定为"电磁与引力辐射反作用同时存在时的运动"，对象是带电小黑洞。对照 ZP、LFW、Gralla 2010 和 2013、Harte–Blanco–Flanagan 2025 的原文，确认耦合情形还没有人严格推导过。
- 提交：`b4ea336`
