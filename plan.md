````markdown
# nnU-Net Agent Planner 项目指导文档

## 0. 项目一句话定义

本项目旨在研究并实现一个基于 Agent 的 nnU-Net 实验规划系统：让 Agent 学习 nnU-Net 的实验规划经验，基于数据集特征、硬件资源和任务目标生成医学图像分割实验 plan，并与 nnU-Net 原生 planner 进行系统对比，最终根据实验结果决定将其产品化为替代式 planner、并行式 planner，或审计/辅助式 Skill。

---

## 1. 项目核心目标

### 1.1 研究目标

本项目首先是一个研究项目，而不是直接假设 Agent 能替代 nnU-Net。

核心问题是：

```text
Agent 能否学习 nnU-Net planner 的启发式经验，并在给定 dataset fingerprint、显存、任务约束的情况下，生成有效的分割实验 plan？
````

进一步要回答：

```text
1. Agent-only planner 是否能达到或超过 nnU-Net planner？
2. Agent 在哪些数据集类型上更容易有效？
3. Agent 在高各向异性、小目标、显存受限、类别不平衡等场景下是否更有优势？
4. Agent 生成的自然语言理由是否和真实实验结果一致？
5. Agent 是否更适合作为 planner、proposal generator、critic，还是实验管理助手？
6. 最终 Skill 应该采用替代式、并行式，还是辅助式设计？
```

### 1.2 工程目标

最终希望形成一个可被 Agent 调用的 Skill，使其能够：

```text
1. 自动检查/询问数据集和硬件信息
2. 调用 nnU-Net 工具提取 dataset fingerprint
3. 读取 nnU-Net default plan
4. 生成 Agent candidate plan
5. 与 nnU-Net plan 对比
6. 检查 plan 合法性和风险
7. 给出训练实验路线
8. 根据实验结果决定是否采用 Agent plan、nnU-Net plan 或并行验证
```

最终产品形态不预设，而由实验结果决定。

---

## 2. 项目基本原则

### 2.1 不用 Agent 替代确定性计算

凡是可以稳定由代码计算的内容，不交给 Agent 猜。

包括：

```text
dataset fingerprint
spacing statistics
shape statistics
intensity statistics
label statistics
class voxel ratio
patch legality
pooling legality
VRAM estimation
training command validity
metric calculation
OOM / failure detection
```

Agent 可以解释这些结果，但不能凭空估计这些结果。

### 2.2 Agent 主要负责经验性决策

Agent 适合参与：

```text
configuration 选择
2D / 3D fullres / cascade 取舍
target spacing 是否需要偏离默认值
patch size / batch size 的折中
显存受限时的实验策略
训练预算分配
是否先跑 smoke test
是否跑多 folds
是否 ensemble
是否怀疑 nnU-Net default plan 对当前数据集不够理想
```

这些决策没有唯一正确答案，且高度依赖上下文，因此适合 Agent 参与。

### 2.3 实验结果是最终裁判

Agent 的 plan 是否更好，不能靠解释判断，必须通过实验判断。

最终判断依据包括：

```text
validation Dice
test Dice
class-wise Dice
small-object Dice
HD95
surface Dice
training time
failed run rate
OOM rate
time-to-good-baseline
额外计算成本
```

### 2.4 nnU-Net default 永远保留为 baseline

无论 Agent 表现如何，nnU-Net default plan 都必须保留。

原因：

```text
1. nnU-Net 是强 baseline
2. nnU-Net plan 可复现
3. Agent plan 需要有明确对照
4. 最终 Skill 需要 fallback
```

即使 Agent 最终表现很好，也不建议完全删除 nnU-Net fallback。

---

## 3. 项目总体路线

项目分为五个阶段。

```text
Stage 1: 构建 Agent planner，并与 nnU-Net planner 直接对比
Stage 2: 多数据集分层实验，分析 Agent 在哪些数据特征上更有效
Stage 3: 根据实验结果决定最终 Skill 形态
Stage 4: 补充 Agent 审计实验
Stage 5: 比较 pure nnU-Net 与 parallel nnU-Net 的最终效果
```

---

## 4. Stage 1：Agent plan vs nnU-Net plan

### 4.1 目标

验证 Agent 学习 nnU-Net 经验后，是否能够独立生成有效实验 plan。

### 4.2 实验组

第一阶段设置两个核心组：

```text
A. nnU-Net default planner
B. Agent-only planner
```

#### A. nnU-Net default planner

直接调用 nnU-Net 原生流程：

```text
fingerprint extraction
experiment planning
preprocessing
training
validation
inference / evaluation
```

这是主 baseline。

#### B. Agent-only planner

Agent 输入：

```text
dataset fingerprint
modality
spacing distribution
shape distribution
anisotropy ratio
label statistics
class imbalance
foreground size
GPU memory
time budget
nnU-Net planning knowledge base
```

Agent 输出：

```text
recommended configuration
target spacing
patch size
batch size
network topology summary
training strategy
fold strategy
ensemble strategy
postprocessing suggestion
expected risk
expected benefit
reasoning summary
fallback plan
```

### 4.3 Agent plan 的输出格式

Agent 必须输出结构化 plan，不能只输出自然语言建议。

建议格式：

```yaml
plan_id: agent_plan_001

task_summary:
  modality: CT / MRI / other
  dimensionality: 2D / 3D
  target_type: organ / tumor / lesion / multi-class
  main_risks:
    - high anisotropy
    - small foreground
    - limited GPU memory

hardware_constraints:
  gpu_memory_gb: 24
  time_budget: medium
  max_parallel_runs: 1

configuration:
  selected_config: 3d_fullres
  alternative_configs:
    - 2d
    - 3d_lowres

spacing:
  target_spacing: [x, y, z]
  rationale: "..."

patch_and_batch:
  patch_size: [x, y, z]
  batch_size: 2
  expected_vram_gb: null

network:
  num_stages: null
  pooling_strategy: null
  kernel_strategy: null
  use_nnunet_default_topology_where_possible: true

training_strategy:
  folds: 1
  smoke_test_first: true
  full_training_after_success: true
  ensemble: false

expected_benefits:
  - "better physical context"
  - "more suitable for anisotropic data"

expected_risks:
  - "higher memory pressure"
  - "possible lower batch diversity"

required_checks:
  - patch legality
  - vram estimation
  - median shape after resampling
  - small object voxel preservation

fallback:
  use_nnunet_default_if:
    - "OOM"
    - "validation Dice worse by threshold"
    - "training unstable"
```

### 4.4 第一阶段关键指标

不仅比较 Dice，还要比较 plan 本身的质量。

#### Plan 合法性指标

```text
plan 是否能成功生成
plan 是否能通过 hard checker
是否出现非法 patch size
是否出现 pooling 不合法
是否出现显存估计严重错误
是否出现训练命令不可执行
```

#### 训练稳定性指标

```text
是否 OOM
是否训练崩溃
是否 loss NaN
是否 validation 不收敛
是否训练时间异常
```

#### 性能指标

```text
mean Dice
class-wise Dice
small-object Dice
HD95
surface Dice
foreground recall
false negative rate
```

#### 成本指标

```text
训练时间
GPU hours
显存占用
额外实验数量
time-to-good-baseline
```

---

## 5. Stage 2：多数据集分层分析

### 5.1 目标

分析 Agent 在什么类型的数据集上可能比 nnU-Net 更有价值。

### 5.2 数据集选择原则

数据集应覆盖不同医学图像分割场景。

建议覆盖：

```text
CT
MRI
多器官分割
肿瘤分割
小目标分割
高各向异性数据
低各向异性数据
样本量较小数据
样本量较大数据
类别不平衡数据
显存压力较大数据
```

### 5.3 分层维度

不要只按数据集名称分析，要按 fingerprint 特征分层。

#### 各向异性

```text
low anisotropy
medium anisotropy
high anisotropy
extreme anisotropy
```

重点观察：

```text
Agent 是否更倾向于选择 2D / anisotropy-aware 方案
Agent 是否能避免不合理的 3D plan
Agent 是否能在 spacing 上做更合适的折中
```

#### 目标大小

```text
large organ
medium organ
small organ
tiny lesion
```

重点观察：

```text
Agent 是否能识别 small-object risk
Agent 是否能提出更合理的 patch/context/sampling 策略
Agent 是否能提升小类别 Dice 或 recall
```

#### 显存预算

```text
8GB
12GB
24GB
48GB
80GB
```

重点观察：

```text
Agent 是否能在显存受限时生成更可运行的 plan
Agent 是否能合理折中 patch size 和 batch size
Agent 是否比 nnU-Net default 更快得到可用 baseline
```

#### 样本量

```text
very small dataset
small dataset
medium dataset
large dataset
```

重点观察：

```text
Agent 是否会过度激进
Agent 是否会建议更保守训练策略
Agent 是否能合理安排 folds 和 validation
```

---

## 6. Stage 3：根据结果决定最终 Skill 形态

实验结束后，根据 Agent 表现选择最终产品设计。

### 6.1 情况 A：Agent 显著好于 nnU-Net

判断标准：

```text
Agent 在多数数据集上性能更好
Agent 的失败率不高
Agent 的 plan 合法率高
Agent 在多个显存设置下稳定
Agent 的额外计算成本可接受
```

最终 Skill 形态：

```text
Agent planner 作为默认 planner
nnU-Net planner 作为 fallback
每次仍然生成 nnU-Net default plan 作为对照
```

不建议完全删除 nnU-Net default。

推荐产品逻辑：

```text
1. 生成 nnU-Net default plan
2. 生成 Agent plan
3. 默认推荐 Agent plan
4. 保留 nnU-Net fallback
5. 如果 Agent plan 失败或表现差，自动回退 nnU-Net plan
```

### 6.2 情况 B：Agent 与 nnU-Net 接近

判断标准：

```text
Agent 和 nnU-Net 平均性能相近
Agent 有时赢，有时输
Agent 在特定数据类型上更有优势
Agent 额外成本不高
```

最终 Skill 形态：

```text
parallel planner design
```

即：

```text
1. nnU-Net 生成 default plan
2. Agent 生成 alternative plan
3. hard checker 过滤非法方案
4. 低成本实验验证两者
5. 选择更好的方案 full training
```

这是最稳妥、最可能落地的形式。

### 6.3 情况 C：Agent 弱于 nnU-Net

判断标准：

```text
Agent 大多数情况下不如 nnU-Net
Agent plan 经常非法或不稳定
Agent 的解释与实验结果不一致
Agent 生成方案没有明显价值
```

最终 Skill 形态：

```text
Agent 不直接做 planner
Agent 退化为 critic / assistant / experiment manager
```

具体功能：

```text
解释 nnU-Net plan
审计 nnU-Net plan 风险
生成实验路线
分析训练日志
分析失败原因
建议是否继续跑 folds / ensemble
帮助写实验报告
```

即使 Agent 不能替代 planner，这个 Skill 仍然有实际价值。

---

## 7. Stage 4：Agent 审计实验

### 7.1 目标

验证 Agent 是否能判断不同 plan 哪个更合理。

这是一个独立研究问题：

```text
Agent 不一定能生成最优 plan，但它能不能判断哪个 plan 更值得跑？
```

### 7.2 审计实验设计

输入多个匿名 plan：

```text
Plan A: nnU-Net plan
Plan B: Agent plan
Plan C: random perturbation plan, optional
```

不告诉审计 Agent 哪个 plan 来自 nnU-Net，哪个来自 Agent。

审计 Agent 需要输出：

```text
risk ranking
expected performance ranking
expected stability ranking
best plan under current GPU budget
best plan for small-object segmentation
best plan for anisotropic data
best plan for fastest baseline
which plan should be trained first
```

### 7.3 审计实验指标

```text
审计排序与真实 validation 排名的一致率
审计排序与真实 test 排名的一致率
审计是否偏向 Agent plan
blind audit 是否优于 non-blind audit
multi-agent audit 是否优于 single-agent audit
审计是否能提前发现 OOM / instability
审计是否能过滤明显坏 plan
```

### 7.4 Subagent 审计设计

可以使用多个 subagent，但要注意：subagent 不是完全独立评审，因为它们可能共享同一模型偏见。

建议角色拆分：

```text
Planner Agent:
负责生成 candidate plan。

Constraint Checker:
代码模块，负责硬约束检查，不由 LLM 执行。

Blind Critic Agent:
匿名审计多个 plan。

Adversarial Critic Agent:
专门找 plan 的潜在失败点。

Budget Critic Agent:
专门从显存、时间、算力角度审计。

Medical Imaging Critic Agent:
专门从小目标、各向异性、模态特征角度审计。

Empirical Selector:
根据真实实验结果做最终选择。
```

重要原则：

```text
subagent audit 是 soft judge
hard checker 和 empirical validation 是 final judge
```

---

## 8. Stage 5：Pure nnU-Net vs Parallel nnU-Net

### 8.1 目标

验证最终产品形态是否真的有价值。

### 8.2 对照组

```text
A. Pure nnU-Net
B. Parallel nnU-Net
```

#### Pure nnU-Net

```text
只使用 nnU-Net default planner
按 nnU-Net 标准流程训练和选择配置
```

#### Parallel nnU-Net

```text
nnU-Net default plan
+ Agent candidate plan
+ hard checker
+ optional critic audit
+ low-budget validation
+ final full training selection
```

### 8.3 评价指标

```text
最终 test Dice 是否提升
class-wise Dice 是否提升
small-object Dice 是否提升
HD95 是否改善
是否减少 failed run
是否减少 OOM
是否更快得到 good baseline
额外 GPU hours 是否可接受
在哪些数据集类型上收益最大
```

---

## 9. 系统架构建议

### 9.1 总体架构

```text
Dataset + GPU budget + user goal
          |
          v
nnU-Net dataset fingerprint extraction
          |
          v
nnU-Net default planner -----------------
          |                              |
          v                              v
Default plan                    Agent planner
          |                              |
          ----------- Candidate plans ----
                         |
                         v
              Deterministic hard checker
                         |
                         v
                  Optional critic agents
                         |
                         v
              Low-budget empirical validation
                         |
                         v
                  Final plan selection
                         |
                         v
                 Full training / inference
```

### 9.2 项目目录结构建议

```text
nnunet_agent_planner/
  README.md
  project_plan.md

  skill/
    SKILL.md
    planning_principles.md
    deviation_policy.md
    output_schema.md
    failure_modes.md

  knowledge/
    nnunet_planning_experience.md
    fixed_parameters.md
    rule_based_parameters.md
    empirical_parameters.md
    anisotropy_guidelines.md
    small_object_guidelines.md
    memory_guidelines.md

  tools/
    extract_fingerprint.py
    run_nnunet_planner.py
    parse_nnunet_plan.py
    agent_generate_plan.py
    validate_plan_constraints.py
    estimate_vram.py
    compare_plans.py
    run_smoke_train.py
    parse_training_logs.py
    evaluate_results.py
    select_final_plan.py

  experiments/
    configs/
    datasets/
    plans/
      nnunet/
      agent/
      parallel/
    logs/
    results/
    reports/

  templates/
    agent_plan_template.yaml
    plan_comparison_report.md
    audit_report.md
    experiment_summary.md
```

---

## 10. Skill 设计原则

### 10.1 Skill 的定位

Skill 不是单纯提示词，也不是重新训练模型。

本项目中的 Skill 应被设计为：

```text
一套可复用的 nnU-Net 实验规划工作流，
包含经验规则、执行流程、工具调用、输出格式、风险控制和回退策略。
```

### 10.2 Skill 触发后应执行的流程

```text
1. 询问或读取数据集路径、任务类型、GPU 显存、时间预算
2. 调用 nnU-Net fingerprint extraction
3. 调用 nnU-Net default planner
4. 解析 default plan
5. 生成 Agent candidate plan
6. 对所有 plan 做 hard constraint check
7. 对比 nnU-Net plan 与 Agent plan
8. 输出推荐实验路线
9. 如果允许执行实验，则先跑 smoke test / low-budget validation
10. 根据结果选择 final plan
11. 生成实验报告
```

### 10.3 Skill 必须遵守的硬规则

```text
Always generate nnU-Net default plan first.
Never modify or replace nnU-Net plan without comparison.
Never claim Agent plan is better without empirical validation.
Every Agent plan must include rationale, risk, and fallback.
Every Agent plan must pass hard constraint checker.
Prefer minimal deviation from nnU-Net default unless strong reason exists.
For high-risk modifications, use smoke test before full training.
If Agent plan fails, fallback to nnU-Net default.
```

---

## 11. Agent 需要学习的 nnU-Net 经验类型

### 11.1 固定参数经验

Agent 应知道哪些东西通常不应随意改：

```text
基础训练流程
预处理执行逻辑
推理流程
metric 计算
checkpoint 管理
默认数据增强管线
默认 loss / optimizer / schedule
```

这些可以解释，但第一版不建议让 Agent 自由改。

### 11.2 Rule-based planning 经验

这是 Agent 最重要的学习目标。

包括：

```text
如何根据 spacing 判断是否各向异性
如何根据 shape 和 spacing 选择 2D / 3D
如何根据 median shape 规划 patch size
如何在显存限制下调整 patch size 和 batch size
如何判断是否需要 cascade
如何处理小目标和类别不平衡
如何理解 physical patch coverage
如何判断 default plan 是否可能损失细节
```

### 11.3 实验策略经验

包括：

```text
什么时候先跑 smoke test
什么时候只跑 1 fold
什么时候跑 5 folds
什么时候 ensemble
什么时候停止某个实验方向
什么时候回退 default
什么时候认为 Agent plan 有继续 full training 的价值
```

---

## 12. Agent plan 与 nnU-Net plan 的比较维度

每次比较至少包含：

```text
configuration:
  nnU-Net 选了什么？
  Agent 选了什么？
  是否不同？

spacing:
  target spacing 是否不同？
  Agent 为什么修改？
  是否可能影响小目标？

patch:
  patch size 是否不同？
  physical coverage 是否不同？
  是否影响上下文？

batch:
  batch size 是否不同？
  是否影响训练稳定性？

topology:
  network depth / stages / pooling 是否不同？
  是否有合法性风险？

cost:
  哪个训练更慢？
  哪个显存压力更大？

risk:
  哪个更可能 OOM？
  哪个更可能过拟合？
  哪个更可能丢失小目标？

recommendation:
  先跑哪个？
  是否需要并行验证？
  失败后如何回退？
```

---

## 13. Hard Checker 设计

Hard checker 是整个系统的安全核心，不能由 Agent 代替。

至少检查：

```text
1. patch size 是否符合网络下采样要求
2. pooling 后 feature map 是否过小
3. batch size 是否合理
4. 预计显存是否超过 GPU memory
5. target spacing 是否导致 median shape 过大或过小
6. physical patch coverage 是否过低
7. small-object voxel count 是否被过度压缩
8. plan 是否能被 nnU-Net training pipeline 接收
9. 训练命令是否可生成
10. 输出路径和 dataset ID 是否合法
```

Hard checker 输出：

```yaml
plan_id: agent_plan_001
status: pass / warning / fail

errors:
  - ...

warnings:
  - ...

estimated_vram_gb: 21.4

risk_level: low / medium / high

recommendation:
  - accept
  - accept_with_smoke_test
  - reject
  - fallback_to_nnunet
```

---

## 14. 实验记录规范

每个数据集、每个 plan 都必须记录：

```text
dataset name
modality
num cases
spacing statistics
anisotropy ratio
label statistics
GPU memory
planner type
plan details
hard checker result
training status
validation metrics
test metrics
training time
failure reason if any
Agent rationale
whether rationale matched result
```

建议每次实验生成一个标准报告：

```text
plan_comparison_report.md
experiment_summary.csv
agent_rationale.json
metrics.json
```

---

## 15. 推荐的最小 MVP

不要一开始做完整系统。建议 MVP 聚焦在三个能力：

### MVP 1：Agent plan generation

输入：

```text
fingerprint + GPU memory + nnU-Net experience knowledge
```

输出：

```text
Agent candidate plan
```

目标：

```text
先验证 Agent 能不能生成合法、清晰、可执行的 plan。
```

### MVP 2：Plan comparison

输入：

```text
nnU-Net default plan
Agent plan
```

输出：

```text
结构化比较报告
```

目标：

```text
弄清楚 Agent 到底在哪些参数上偏离了 nnU-Net。
```

### MVP 3：Hard checker

输入：

```text
candidate plan
```

输出：

```text
pass / warning / fail
```

目标：

```text
防止 Agent 生成不可运行方案。
```

只有这三个模块稳定后，再做训练实验。

---

## 16. 论文/报告可能的结论路径

### 16.1 正结果路径

如果 Agent 表现好：

```text
LLM Agent can learn transferable planning heuristics from nnU-Net and generate competitive or superior experiment plans, especially under anisotropic or resource-constrained conditions.
```

中文：

```text
LLM Agent 能够学习 nnU-Net 的规划启发式，并在高各向异性或资源受限场景下生成具有竞争力甚至更优的实验方案。
```

### 16.2 中性结果路径

如果 Agent 与 nnU-Net 接近：

```text
LLM Agent is not a reliable replacement for nnU-Net planner, but can serve as a useful proposal generator in a parallel planning framework.
```

中文：

```text
LLM Agent 不足以稳定替代 nnU-Net planner，但可以作为并行规划框架中的候选方案生成器。
```

### 16.3 负结果路径

如果 Agent 明显弱：

```text
LLM Agent can produce plausible explanations, but struggles to match the robustness of nnU-Net’s rule-based planner. Its best role is plan explanation, risk auditing, and experiment management.
```

中文：

```text
LLM Agent 能生成看似合理的解释，但难以达到 nnU-Net rule-based planner 的稳健性。其更合适的角色是 plan 解释、风险审计和实验管理。
```

---

## 17. 最终成品 Skill 的三种可能形态

### 17.1 替代式 Skill

适用条件：

```text
Agent 多数情况下显著优于 nnU-Net
```

设计：

```text
Agent planner 为默认
nnU-Net planner 为 fallback
```

### 17.2 并行式 Skill

适用条件：

```text
Agent 和 nnU-Net 各有胜负
```

设计：

```text
nnU-Net default plan + Agent candidate plan
hard checker + low-budget validation
最终选择更优方案
```

这是目前最推荐的目标形态。

### 17.3 辅助式 Skill

适用条件：

```text
Agent planner 不可靠
```

设计：

```text
Agent 不直接改 plan
只做解释、审计、排错、日志分析、实验管理
```

---

## 18. 当前最推荐的项目定位

建议当前将项目定位为：

```text
An empirical study and prototype system for evaluating LLM agents as proposal generators and critics for nnU-Net experiment planning.
```

中文：

```text
一个用于评估 LLM Agent 作为 nnU-Net 实验规划候选生成器和审计器的实证研究与原型系统。
```

不要一开始宣称：

```text
Agent 可以替代 nnU-Net。
```

而是宣称：

```text
我们研究 Agent 能否学习 nnU-Net 的规划经验，以及它在何种条件下可以补充或改进 nnU-Net planner。
```

这更稳，也更容易写成论文或项目报告。

---

## 19. 立即可执行的下一步

建议按这个顺序推进：

```text
1. 整理 nnU-Net planner 经验知识库
2. 确定 Agent plan 输出 schema
3. 写一个 parser，读取 nnU-Net default plans
4. 写 Agent planner prompt / Skill draft
5. 写 hard checker
6. 在 1 个小数据集上跑 dry run，不训练，只比较 plan
7. 在 1 个数据集上跑 smoke training
8. 扩展到 3-5 个数据集
9. 做第一轮 Agent vs nnU-Net 对比
10. 根据结果决定是否加入审计 Agent 和 parallel selection
```

---

## 20. 最终总结

这个项目的主线应该是：

```text
先研究 Agent 能不能学会 nnU-Net planner 的经验；
再判断 Agent 应该替代、并行，还是辅助 nnU-Net；
最后把实验结论沉淀成一个可靠的 Skill。
```

最重要的原则是：

```text
Agent 负责生成经验性候选；
nnU-Net 负责提供强 baseline；
hard checker 负责排除非法方案；
实验结果负责最终裁决；
Skill 负责把这套流程稳定复用。
```

一句话版本：

> 不要直接把 Agent 做成“更聪明的 nnU-Net”。先把它做成一个可评估的 nnU-Net planning competitor，再根据实证结果决定它最终是 planner、parallel optimizer，还是 critic assistant。

```
```
