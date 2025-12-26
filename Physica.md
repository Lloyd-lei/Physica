# Physica：面向物理推导的符号表达与编译系统（Architecture Design）

## 1. 项目目标与非目标

### 目标（Goals）

* 用统一的树结构表达数学与物理对象：代数、微积分、张量、算子、坐标系、流形、测度等。
* 将“判别器（Recognizer）”作为核心能力：识别表达式所属结构与可用变换（Fourier、谱分解、ODE/PDE 离散化、张量收缩、概率测度→MCMC 等）。
* 提供“转换器/编译器（Compiler）”：将高层符号表达自动降阶为可高性能执行的 IR（矩阵/稀疏/算子图/采样图），后端对接 NumPy / PyTorch / JAX / CUDA。
* 面向本科到研究生早期物理常用推导链条：力学、电磁、量子、统计、连续介质与数值方法的可扩展支持。

### 非目标（Non-Goals）

* 第一阶段不追求通用“全自动求解器”，而追求：

  1. 表达正确
  2. 语义正确（空间/量纲/坐标）
  3. 规则化简与可编译（可降阶为数值计算）

---

## 2. 顶层目录结构

physica/

* pyproject.toml
* README.md
* docs/

  * design.md
  * examples/
  * roadmap.md
* physica/

  * **init**.py
  * core/                （表达树：Expr AST，本体）
  * context/             （语境树：Space/Coordinate/Metric/Measure/Basis）
  * semantic/            （物理语义：量纲、算子语义、张量指标语义）
  * recognizer/          （判别器：识别对象结构与 traits）
  * ir/                  （中间表示：矩阵/算子图/采样图/离散化网格等）
  * compiler/            （编译/降阶：Expr+Context → IR → backend）
  * engine/              （规则引擎：代数/微积分/级数/变分/线性代数的符号规则）
  * transform/           （重写与化简：canonical form、pattern rewrite、维度检查）
  * physics/             （物理套路库：课程级 API，不引入新底层机制）
  * backend/             （后端：numpy/torch/jax/cuda + codegen + runtime）
  * dsl/                 （用户接口：像写公式一样写 Python）
  * utils/               （错误类型、缓存、调试、日志）
* tests/

  * core/
  * context/
  * semantic/
  * recognizer/
  * compiler/
  * physics/

---

## 3. core/ —— 表达树（Expr AST）

目标：只关心“形式结构”，不做物理判断、不依赖 numpy/torch。

core/

* expr.py

  * Expr 基类：不可变、可哈希（便于 memoization）
  * 标准接口：children、replace、free_symbols、structural_hash
* atom.py

  * Symbol、Const、Number、Rational、ComplexConst（常量节点必须独立于变量）
* operations.py

  * Add、Mul、Pow、Neg、Div 等基础节点
* function.py

  * FunctionSymbol（如 sin、exp、LegendreP）
  * FunctionCall(name, args)
* calculus.py

  * Derivative(expr, var/dir)、Integral(expr, measure)、Limit(expr, …)
  * 保持“未求值对象”优先；规则引擎能化简则化简，否则保持符号形态
* tensor.py

  * TensorExpr、IndexExpr（纯结构，不含指标语义）
* operator.py

  * OperatorSymbol、OperatorApply(op, state/expr)（纯结构）
* equation.py

  * Eq(lhs, rhs)、Assumptions（假设系统入口）

关键原则：

* “不会”就保持为符号节点，不强行报错或数值化。
* 一切高阶含义交给 context/semantic/recognizer/engine。

---

## 4. context/ —— 语境树（Space / Coordinate / Metric / Measure / Basis）

目标：把“数学世界”显式化，让微积分与几何操作有语义。

context/

* space.py

  * RealLine、Rn、R3、HilbertSpace、BanachSpace、Manifold
* coordinate/

  * system.py

    * Cartesian(x,y,z)、Cylindrical(r,θ,z)、Spherical(r,θ,φ)
  * chart.py

    * Chart(U→R^n)（流形坐标图）
  * transform.py

    * 坐标变换、Jacobian、pullback/pushforward 基本对象
* metric.py

  * EuclideanMetric、RiemannianMetric(g_ij(x))、MinkowskiMetric
* measure.py

  * dx、dV、sqrt(det(g)) d^n x、概率测度 μ
* basis.py

  * FourierBasis、PolynomialBasis（Legendre/Hermite）、EigenBasis、FEMBasis
* registry.py

  * ContextRegistry：用来快速查找默认坐标系、默认测度等

关键原则：

* Derivative/Integral 的解释依赖 Context（例如协变导数、Laplace–Beltrami、体积元）。
* Context 是“附着在表达式评估/编译阶段”的，不污染 core AST。

---

## 5. semantic/ —— 物理语义层（量纲/张量语义/算子语义）

semantic/

* quantity/

  * dimension.py

    * Dimension（L, M, T, Q, Θ…）与维度代数
  * unit.py

    * SI/CGS/自然单位系统、单位换算与规范化
  * quantity.py

    * QuantitySymbol(name, dimension, unit)
* tensor/

  * index.py

    * 上下指标、Einstein 求和规则、dummy index 管理
  * contraction.py

    * 收缩规则、指标提升/降低（依赖 metric）
* operator/

  * operator.py

    * 线性算符、Hermitian/Unitary traits 的承载
  * commutator.py

    * [A,B]、反对易子 {A,B}
  * algebra.py

    * 正规序（normal ordering）、对易关系表
* domain/

  * field.py

    * RealField、ComplexField、FiniteField（可扩展）
  * analytic.py

    * Holomorphic、CR 条件相关标记（第一阶段可先做判别不做求解）

关键原则：

* semantic 提供“约束与一致性检查”，例如量纲不匹配直接报错。
* semantic 不负责高层识别（那是 recognizer）。

---

## 6. recognizer/ —— 判别器（最重要）

目标：从 Expr + Context 推出结构信息与可用变换能力（traits/capabilities）。

recognizer/

* base.py

  * Recognizer 抽象类：match(expr, ctx) → Evidence/Traits
* registry.py

  * 多判别器注册、优先级、组合规则（多标签，不是 if-else）
* traits.py

  * TraitSet：linear、bilinear、self_adjoint、periodic、L2、separable、elliptic_pde 等
* algebraic/

  * polynomial.py：多项式/正交多项式家族判别
  * series.py：Taylor/Fourier 结构判别
  * rational.py：有理函数判别
* analytic/

  * ode.py：线性/常系数/可化为一阶系统等判别
  * pde.py：椭圆/抛物/双曲；分离变量可能性；边界条件结构
  * eigenproblem.py：本征问题结构
* geometry/

  * manifold.py：是否依赖 chart/metric；是否可定义 covariant derivative
  * differential_forms.py：k-form/外微分结构（可作为二期）
* probabilistic/

  * measure.py：概率测度/似然/后验结构判别
  * mcmc_target.py：能否构造采样目标（logp、grad-logp）
* physics/

  * symmetries.py：守恒量/对称性初步判别（Noether 线索）
  * operator_classes.py：Hamiltonian/Laplacian/Generator 等模式识别

输出形式（建议）：

* RecognizeResult = {traits, objects, suggested_transforms, evidence, confidence}

---

## 7. ir/ —— 中间表示（可执行结构）

目标：把“符号世界”降到“数值世界”前的稳定 IR。

ir/

* matrix.py

  * DenseMatrixIR、SparseMatrixIR、BlockMatrixIR
* operator_graph.py

  * OperatorGraphIR：节点=算子/变换，边=数据流（便于编译到 torch/jax）
* discretization.py

  * GridIR、MeshIR、StencilIR（PDE/算子离散化）
* probabilistic_graph.py

  * LogDensityIR、SamplerIR（MCMC/VI）
* tensor_ir.py

  * EinsumIR、ContractionPlanIR（对接 torch.einsum / XLA）
* metadata.py

  * dtype、device、shape、assumptions

---

## 8. compiler/ —— 编译与降阶（Expr+Context → IR → backend）

compiler/

* pipeline.py

  * compile(expr, ctx, target="matrix|graph|sampler|codegen")
  * 标准流程：recognize → select_lowering → lower_to_ir → optimize_ir → emit
* lowering/

  * ode_to_state_space.py：ODE → 一阶系统 → MatrixIR
  * pde_to_matrix.py：PDE + basis/mesh → SparseMatrixIR
  * tensor_to_einsum.py：TensorExpr → EinsumIR
  * operator_to_matrix.py：算子在给定 basis 下的矩阵表示
  * measure_to_mcmc.py：概率测度 → LogDensityIR/SamplerIR
* optimize/

  * cse.py：公共子表达式消除
  * sparsity.py：稀疏结构推断
  * fusion.py：算子融合（适配 GPU）
* emit/

  * numpy.py、torch.py、jax.py、cuda.py（后端生成/运行桥接）

关键原则：

* engine/transform 负责“符号化简”，compiler 负责“可执行化”。
* compile 只能依赖 IR 与 backend，不可把 torch 侵入 core/engine。

---

## 9. engine/ —— 数学规则引擎（符号层计算）

engine/

* algebra.py：展开、合并同类项、因式分解（初期可简化）
* calculus.py：diff/limit/integral 的规则系统（未知保持符号节点）
* series.py：taylor/fourier series 的形式化构造与截断
* functional.py：Euler–Lagrange、泛函导数、约束处理
* linear_algebra.py：内积、投影、正交化、形式本征分解（不必求值）
* differential_eq.py：ODE/PDE 的形式化重写（用于 recognizer/compile 前预处理）

---

## 10. transform/ —— 化简与重写（canonicalization）

transform/

* rewrite.py：通用重写规则与匹配器（pattern matching）
* simplify.py：主入口 simplify(expr, ctx, assumptions)
* chain_rule.py：链式法则规范化（为 diff 提供统一输出形态）
* commutator_nf.py：对易代数正规形
* tensor_simplify.py：指标整理、自动重命名 dummy index
* dimension_check.py：量纲检查与自动规范化（如自然单位）

---

## 11. physics/ —— 物理套路库（课程级 API）

physics/

* mechanics/

  * lagrangian.py：L(q, dq, t) → Euler–Lagrange → 方程组
  * hamiltonian.py：Legendre 变换、正则方程（形式）
* quantum/

  * schrodinger.py：Hψ=Eψ、时间演化算子
  * harmonic_osc.py：升降算符与谱结构（偏符号）
  * angular_momentum.py：SU(2) 表示、对易关系（可扩展到 group/rep）
* em/

  * fields.py：E,B,φ,A；Gauge 变换形式化
  * maxwell.py：Maxwell 方程与算子形式（∇·、∇×、□）
* statmech/

  * ensemble.py：Z、F、μ；概率测度与期望形式化（连接 probabilistic IR）
* fluids/

  * navier_stokes.py：算子形式、离散化入口（与 compiler 对接）

原则：

* physics 只组合既有能力，不发明底层表达/规则。

---

## 12. backend/ —— 数值后端与代码生成

backend/

* numpy_codegen.py：生成可运行 numpy 函数/矩阵
* pytorch_codegen.py：生成 torch Module 或可 autograd 的算子图
* jax_codegen.py：生成 JAX 可 JIT 的函数
* cuda_codegen.py：可选，后期做 kernel lowering
* runtime.py：统一执行接口（device/dtype/seed 管理）

---

## 13. dsl/ —— 用户接口（像写公式一样写）

dsl/

* symbols.py：symbols("x y z"), quantity_symbols 带量纲
* functions.py：sin, cos, exp, LegendreP, HermiteH 等
* operators.py：grad/div/curl/Laplacian、DiracBraKet 简写
* shortcuts.py：常用物理套路一键入口（Fourier、nondim、state_space）

---

## 14. utils/ 与 tests/

utils/

* errors.py：DimensionError、DomainError、AssumptionError、NotRecognizedError
* cache.py：memoization、structural hashing
* debug.py：expr pretty dump、recognizer trace

tests/

* 针对每层建立“不可回归”的测试：

  * AST 正确性
  * 量纲一致性
  * 判别器识别覆盖
  * compile 输出 IR 的结构正确性
  * 后端运行一致性（与数值基准对比）

---

## 15. 开发路线（建议）

Phase 0（MVP）

* core Expr + context 基础（R, Rn, Cartesian/Cylindrical）
* semantic quantity（量纲）+ transform dimension_check
* engine diff 的基础规则 + chain rule 规范化
* recognizer：polynomial、linear_ode、tensor_rank2、probability_measure（最小版）
* compiler：tensor→einsum，linear_ode→state_space→matrix
* backend：numpy + torch（先做两个）

Phase 1（物理可用）

* metric/measure 完整（体积元、曲线坐标 Jacobian）
* Fourier/orthogonal polynomials 判别 + 降阶
* PDE（基础分类 + 简单离散化入口）
* 概率表达：logp 结构 + MCMC IR

Phase 2（研究向）

* manifold chart/connection/curvature 的符号接口
* operator graph 优化、JAX/XLA 融合
* 流体/热/粒子动力学的算子化仿真模板

---

## 16. 设计底线（必须坚持的三条）

1. core/engine 不依赖 numpy/torch/jax
2. “不会”就保持符号对象，不要硬算或硬报错
3. Recognizer 输出 traits（多标签能力集），Compiler 只根据 traits 选择 lowering
