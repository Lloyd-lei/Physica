# Physica 代码规范

## 0. 适用范围

本规范适用于 `physica/` 目录下所有 Python 代码、测试、以及 `docs/examples` 示例代码。

目标：

* **表达树（Expr）不可变、可哈希、可缓存**
* **Context/语境与 Expr 解耦**
* **Recognizer/Compiler/Backend 的依赖方向严格单向**
* **用类型系统 + Protocol/ABC 达到“像 Rust 一样严谨”的扩展方式**

---

## 1. 目录与依赖边界（必须遵守）

### 1.1 依赖方向（单向）

允许依赖：

* `core`：**不依赖任何其它模块**
* `context`：可以依赖 `core`（仅用于引用 Expr/符号），但不依赖 `engine/backend`
* `semantic`：可以依赖 `core/context`，不依赖 `backend`
* `engine`：依赖 `core`（可选依赖 `context/semantic` 的**接口层**），不依赖 `backend`
* `transform`：依赖 `core/engine`（可选 `context/semantic`），不依赖 `backend`
* `recognizer`：依赖 `core/context/semantic`，不依赖 `backend`
* `ir`：**不依赖 `core`（建议）**；最多依赖少量公共类型（shape/dtype metadata）
* `compiler`：依赖 `recognizer/engine/transform/ir/context/semantic`，不依赖具体后端运行时
* `backend`：只依赖 `ir`（以及 Python 标准库），**不得依赖 `core`**
* `physics`：依赖上层 API（engine/transform/compiler），不引入新的底层机制
* `dsl`：依赖 `core/context/semantic` 与少量 façade API

禁止依赖（常见“炸架构”来源）：

* `core` 引入 `numpy/torch/jax`
* `engine/transform` 引入 `torch`（任何形式）
* `backend` 直接操作 `Expr`

### 1.2 “接口层”的定义

凡是跨模块边界调用，优先通过：

* `Protocol`（结构化接口）
* 或 `ABC + @abstractmethod`

而不是通过“深继承树”或“直接 import 具体实现”。

---

## 2. 代码风格统一（格式化、命名、导入）

### 2.1 格式化工具（强制）

* `black`：统一格式
* `ruff`：lint + import 排序 + 常见错误
* `pyright`（推荐）或 `mypy`：静态类型检查

要求：

* 本仓库必须提供 `pyproject.toml` 统一配置
* CI 必须跑 `ruff`, `pyright/mypy`, `pytest`

### 2.2 命名规范

* 模块名：`snake_case.py`
* 类名：`PascalCase`
* 函数/方法：`snake_case`
* 常量：`UPPER_SNAKE_CASE`
* 内部私有：`_leading_underscore`

避免：

* 无意义命名（`tmp`, `data1`, `foo`）出现在 core/engine/recognizer 等关键层

### 2.3 Import 规则

* 必须使用绝对导入：`from physica.core.expr import Expr`
* 不允许跨层循环导入；出现循环必须通过“接口层”拆开
* 不允许在模块顶层导入重型依赖（torch/jax）到非 backend 层

---

## 3. 类型系统与严谨性（像 Rust 一样的核心）

### 3.1 必须开启类型检查（强制）

* 所有 public API 必须带类型注解
* `core/context/semantic/recognizer/compiler/ir/backend`：**100% 类型覆盖**
* 示例代码可适当降低，但不得破坏公共接口

### 3.2 Protocol 优先于继承（Trait 思想）

对于“能力/接口”，用 `Protocol` 表达，而非继承链。

* `Expr`：结构接口（children/free_symbols/hash）
* `Recognizer`：`match(expr, ctx) -> RecognizeResult | None`
* `Lowering`：`supports(traits, ctx) -> bool`，`lower(expr, ctx) -> IR`

### 3.3 不变量（invariants）写进类型/构造器

例如：

* `Expr` 节点必须不可变
* `Add(args)` 必须规范化（可选：排序、扁平化）以保证结构稳定
* `Index` 必须区分上下指标
* `QuantitySymbol` 必须携带 dimension

如果无法靠静态类型表达，就在构造器中校验并抛出明确错误。

---

## 4. core：表达树（Expr AST）规则（最严格的一层）

### 4.1 不可变与可哈希（强制）

* 使用 `@dataclass(frozen=True, slots=True)`（或等价方案）
* 节点属性只读
* 节点必须可用于 dict key（支持 memoization）

### 4.2 “数字不是变量”（强制）

* `Const/Number/Rational/ComplexConst` 必须是独立节点
* 禁止把 `2` 转成 `Symbol("2")`

### 4.3 运算符重载规则（统一）

* `Expr.__add__` 等返回新的 AST 节点，不做数值计算
* 必须实现 `__radd__` 等，保证 `2 + x` 可用
* 允许提供 `to_expr()` coercion：把 Python 数字转为 `Const`

### 4.4 “不会就保持符号对象”（强制）

`Derivative/Integral/Limit` 等节点是合法表达式；引擎化简失败必须返回节点本身，而不是报错或数值化。

---

## 5. context：空间/坐标/流形语境规则

### 5.1 Context 与 Expr 解耦（强制）

* `Expr` 不直接存 `Context`
* 对外 API：`simplify(expr, ctx)`, `diff(expr, var, ctx)` 等显式传入 ctx
* Context 必须是轻量不可变对象，建议 `@dataclass(frozen=True, slots=True)`

### 5.2 Context 必须包含最小语义集合

建议最小字段：

* `space`
* `coordinate_system`（可选）
* `metric`（可选）
* `measure`（可选）
* `assumptions`（可选）

---

## 6. semantic：量纲/算子/张量语义规则

### 6.1 量纲错误必须早失败（fail fast）

* 维度不匹配必须抛 `DimensionError`
* 单位换算必须显式；禁止默默转换

### 6.2 张量指标规则（Einstein summation）

* dummy index 重命名必须稳定（避免化简后索引冲突）
* 上下指标提升/降低必须依赖 `metric`，没有 metric 时不允许提升/降低

### 6.3 算子代数（非交换）规则

* 默认“不可交换”，除非被明确标注可交换
* 对易关系表必须集中管理（registry），禁止散落在各模块

---

## 7. recognizer：判别器规则（项目核心之一）

### 7.1 判别器不修改表达式（强制）

Recognizer 只能“读” `Expr + Context`，输出：

* `kind`（对象类别：linear_ode / polynomial_family / hermitian_operator…）
* `traits`（能力集：linear / periodic / L2 / self_adjoint…）
* `evidence`（可选：解释路径）
* `confidence`（可选）

### 7.2 多标签（TraitSet）而不是单分类（enum）

同一个对象可以同时拥有多个 traits；禁止 `if-else` 单一路径决定一切。

### 7.3 Recognizer 注册机制

* 统一 registry（按优先级）
* 允许多个 recognizer 同时命中，最终合并 traits
* 必须可追踪：提供 debug trace（可选）

---

## 8. engine/transform：规则引擎与化简规则

### 8.1 engine 负责“符号规则”，不负责“数值执行”

* `engine.diff()` 做规则推导
* 做不到就返回 `Derivative(expr, var)`
* 不允许调用 numpy/torch

### 8.2 transform 负责 canonical form 与 rewrite

* `simplify()` 只做“形式规范化”，不做高层编译
* rewrite 规则必须：

  * 可测试
  * 可组合
  * 不依赖随机状态

### 8.3 稳定输出（重要）

同一表达式重复 simplify 的输出必须结构一致（canonical），否则缓存/判别器会崩。

---

## 9. compiler/ir/backend：编译与数值执行的严谨边界

### 9.1 backend 只吃 IR（强制）

禁止：

* `backend.numpy.emit(expr)` 直接接受 Expr

正确：

* `ir = compile(expr, ctx, target="matrix")`
* `backend.numpy.run(ir)`

### 9.2 IR 必须显式携带 metadata

至少：

* dtype
* shape
* sparsity（可选）
* device（backend 决定也行）

### 9.3 lowering 的扩展方式（稳定）

新增能力必须通过：

* 新增 recognizer（或扩展已有 recognizer traits）
* 新增 lowering（Expr+Context → IR）
* backend 不需要知道物理语义，只执行 IR

---

## 10. 错误处理规范（errors）

所有错误必须继承统一基类，例如 `PhysicaError`，并分层命名：

* `DimensionError`（semantic）
* `DomainError`（complex/real 等域冲突）
* `AssumptionError`（假设不满足）
* `NotRecognizedError`（recognizer 无法识别）
* `NotLowerableError`（无法编译到目标）
* `BackendError`（运行时错误）

要求：

* 错误信息必须包含：对象、上下文、建议动作（例如“需要 metric 才能提升指标”）

---

## 11. 测试规范（tests）

### 11.1 测试分层

* `tests/core`: AST 结构、哈希、不可变性、运算符构造
* `tests/context`: 坐标/测度/metric 的构造与一致性
* `tests/semantic`: 量纲、指标、对易规则
* `tests/recognizer`: 给定表达式能否正确输出 traits/kind
* `tests/compiler`: lowering 输出 IR 的结构正确性（shape/dtype/sparsity）
* `tests/backend`: IR 在 numpy/torch/jax 的一致性（小规模）

### 11.2 核心测试必须是确定性的

* 禁止依赖随机数（除非设置固定 seed 并明确声明）
* 判别器 confidence 若涉及启发式，必须可配置禁用

---

## 12. 文档与 Docstring 规范

### 12.1 public API 必须写 docstring

每个公开函数/类至少说明：

* 输入/输出类型
* 依赖的 Context/Assumptions
* 做不到时的行为（返回未求值对象 or 抛错）

### 12.2 docs/examples 必须可运行

* 每个 example 最好对应一条测试（doctest 或 pytest）

---

## 13. 性能与缓存规范（memoization）

* `Expr` 必须可哈希，允许全局/局部 memoization
* 重写/化简应该支持缓存（结构哈希）
* 禁止在 core 节点里做昂贵计算；昂贵计算放在 engine/transform/compiler，并允许缓存

---

## 14. Git/CI 规范（建议但强烈推荐）

* 每次 PR 必须通过：ruff + pyright/mypy + pytest
* commit message 建议遵循约定式（可选）：

  * `core: ...`
  * `recognizer: ...`
  * `compiler: ...`
  * `backend: ...`

---

## 15. “禁止事项”清单

* 在 `core` 里引入 `numpy/torch/jax`
* 把 `Context` 塞进每个 `Expr` 节点
* 用继承链表达能力（traits），导致类爆炸
* `recognizer` 修改表达式或执行数值计算
* `backend` 直接处理 `Expr`
* “不会就报错”，导致系统无法渐进扩展（应保持符号节点）

---

## 16. 开发检查清单

* 我写的东西是否只依赖允许的层？
* public API 是否有类型注解与 docstring？
* Expr 节点是否 immutable + hashable？
* “不会”时是否返回未求值节点而不是乱算？
* 是否写了 tests 覆盖最关键路径？
* 是否能被 recognizer/compile 管线复用而不重写逻辑？
