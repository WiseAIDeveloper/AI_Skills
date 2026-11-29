# 现有技能分析与整合建议

## 实施记录 — 2026-09-15

本次检查发现 `skills/` 为空，根目录 `SKILL.md` 也不存在；下方原评审中“已实现”的描述与本次起始状态不一致。现已按建议补建四个独立技能，保留后文作为原始方案，实施状态以本节为准。

- `skills/ekyc-stack-deploy/`：应用部署、远程连接、Compose／仓库、加密镜像／许可证、部署验证。
- `skills/ekyc-rhel-host-prep/`：容器存储和 NVIDIA 主机准备，包含变更前置条件、回滚和验收。
- `skills/jmeter-stress-test/`：通用检查、执行和结果分析，MyDigi 内容独立放入参考文档。
- `skills/mydigi-jmeter-notion-report/`：独立 Notion 报告技能，保留原三个用例并补充边界场景。

每个技能均包含规范名称一致的 `SKILL.md`、`agents/openai.yaml`、参考文档和 `evals/evals.json`，合计 24 个评估场景。四个技能通过 `quick_validate.py`；另已检查内部链接、YAML／JSON、技能名与默认提示词一致性。独立审查已逐项核对 24 个场景，未发现阻塞问题；这是指令层面的行为审查，不代表已在真实主机或 Notion 上完成集成测试。

### 原始内容去向

| 原始内容 | 实际落点（相对于 `skills/`） |
| --- | --- |
| eKYC 入口 Ground Rules／Workflow | `ekyc-stack-deploy/SKILL.md`；主机变更边界放入 `ekyc-rhel-host-prep/SKILL.md` |
| eKYC Known Good Deployment | `ekyc-stack-deploy/references/deployment-validation.md` 历史基线 |
| remote-access 全文 | `ekyc-stack-deploy/references/remote-access.md` |
| compose-and-registry 检查／迁移／拉取／错误 | `ekyc-stack-deploy/references/compose-and-registry.md`；版本集合移入历史基线 |
| deploy-and-healthcheck 加密身份／许可证 | `ekyc-stack-deploy/references/encrypted-images-and-licensing.md` |
| deploy-and-healthcheck 部署／Face Tamper／eKYC 检查／记录 | `ekyc-stack-deploy/references/deployment-validation.md` |
| podman-storage 全部主题 | `ekyc-rhel-host-prep/references/container-storage.md` |
| gpu-cdi 全部主题 | `ekyc-rhel-host-prep/references/nvidia-runtime.md` |
| JMeter 连接／测试族／合并模型／历史基线 | `jmeter-stress-test/references/mydigi.md`；通用模型同时提炼到入口 |
| JMeter Validate Safely | `jmeter-stress-test/SKILL.md` 与 `references/result-analysis.md` |
| JMeter Notion 分流 | `jmeter-stress-test/SKILL.md` 的 Report Findings |
| Notion 全部决策规则／评估 | `mydigi-jmeter-notion-report/SKILL.md` 与 `evals/evals.json`；版式移至 `references/report-format.md` |
| 旧 UI 元数据 | 四个技能各自的 `agents/openai.yaml`，统一规范名称 |

缺少观察日期的 eKYC 历史值明确标注“2026-09-15 导入，原观察日期未知”，不伪造验证日期。原始 `existing_skills/` 保留用于对照；未归档、删除、连接远程主机或发布 Notion。项目 `AGENTS.md` 已按实际目录修正，移除不存在的根 `SKILL.md` 指引。

## 范围

本报告评审 `existing_skills/` 下的各项技能文件，并建议如何将有用内容整合到本仓库。本文记录整合方案和章节路径清单。已新增通用技能 `skills/jmeter-stress-test/`；其他三个技能仍为建议结构。`existing_skills/` 原始材料保留供对照。

## 核心结论

不建议把所有内容合并到根目录的 `SKILL.md`。当前根技能是一个精简的仓库维护技能，而导入的材料服务于四种不同的用户意图，操作风险也不同：

1. 部署并验证 eKYC 应用栈。
2. 准备或修复 RHEL 容器／GPU 主机环境。
3. 检查、解释或运行任意项目的 JMeter 负载／压力测试。
4. 将 JMeter 对比报告发布到 Notion。

建议在新的 `skills/` 目录下划分为四个可独立发现和触发的技能。每个入口文件 `SKILL.md` 保持简短，详细命令和历史观察记录放入参考文档；Notion 报告技能应提升为顶层技能，不再嵌套于其他技能内。

建议的目录结构：

```text
AI_Skills/
├── AGENTS.md
├── SKILL.md                         # 仓库维护技能
└── skills/
    ├── ekyc-stack-deploy/
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── evals/evals.json
    │   └── references/
    │       ├── remote-access.md
    │       ├── compose-and-registry.md
    │       ├── encrypted-images-and-licensing.md
    │       └── deployment-validation.md
    ├── ekyc-rhel-host-prep/
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   ├── evals/evals.json
    │   └── references/
    │       ├── container-storage.md
    │       └── nvidia-runtime.md
    ├── jmeter-stress-test/          # 已实现；其余技能为建议
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/
    │       ├── mydigi.md
    │       └── result-analysis.md
    └── mydigi-jmeter-notion-report/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── evals/evals.json
        └── references/
            └── report-format.md
```

这样既能集中管理相关知识，也能避免单个技能范围过大，导致互不相关的部署、性能测试和报告请求都触发同一个技能。

## Path list：`<skill>/<section>`

以下是按职责整理的章节索引。`<section>` 是主题标识；“落点”给出实际或建议的文件／章节，未表示每个主题都要建立文件夹。落点相对于 `skills/<skill>/`。eKYC 和 Notion 行均为待实施建议；`jmeter-stress-test` 行已实现。Notion 报告暂保留 MyDigi 专属范围。

| Path                                               | 内容                                         | 落点                                                     |
| -------------------------------------------------- | -------------------------------------------- | -------------------------------------------------------- |
| `ekyc-stack-deploy/scope-and-target`               | 目标、部署目录、引擎、权限与变更范围         | `SKILL.md`                                               |
| `ekyc-stack-deploy/remote-access`                  | 连接脚本依赖、工作目录、命令引用与基线检查   | `references/remote-access.md`                            |
| `ekyc-stack-deploy/compose-and-registry`           | Compose 检查、仓库迁移、拉取镜像及错误诊断   | `references/compose-and-registry.md`                     |
| `ekyc-stack-deploy/encrypted-images-and-licensing` | 加密镜像身份与许可证安装                     | `references/encrypted-images-and-licensing.md`           |
| `ekyc-stack-deploy/deployment-validation`          | 部署、Face Tamper／eKYC 检查及运行记录       | `references/deployment-validation.md`                    |
| `ekyc-stack-deploy/deployment-baseline`            | 注明日期的已验证部署状态                     | `references/deployment-validation.md` 的基线章节         |
| `ekyc-rhel-host-prep/scope-and-handoff`            | 主机准备的触发条件和部署技能交接             | `SKILL.md`                                               |
| `ekyc-rhel-host-prep/container-storage`            | 容量检查、存储迁移、Libpod 不匹配及验收      | `references/container-storage.md`                        |
| `ekyc-rhel-host-prep/nvidia-runtime`               | GPU 故障、驱动、Toolkit、CDI 和启动验证      | `references/nvidia-runtime.md`                           |
| `jmeter-stress-test/scope-and-inputs`              | 确定操作、项目、目标、计划及结果位置         | `SKILL.md` → Scope and Inputs                            |
| `jmeter-stress-test/inspect-the-plan`              | 检查 JMX、runner、插件、参数和结果配置       | `SKILL.md` → Inspect the Plan                            |
| `jmeter-stress-test/load-model`                    | 本地／分布式模型、线程语义及参与证据         | `SKILL.md` → Load Model                                  |
| `jmeter-stress-test/run-a-test`                    | 执行授权、负载、中止条件、输出冲突和结果收集 | `SKILL.md` → Run a Test                                  |
| `jmeter-stress-test/analyze-results`               | JTL 格式、安全解析与数据保密                 | `SKILL.md` → Analyze Results                             |
| `jmeter-stress-test/completion-evidence`           | 阶段完成证据和中断阶段处理                   | `references/result-analysis.md` → Completion Evidence    |
| `jmeter-stress-test/metrics`                       | 完整窗口吞吐量、延迟、错误率及混合负载       | `references/result-analysis.md` → Metrics                |
| `jmeter-stress-test/comparisons-and-errors`        | 相同阶段对比、安全错误分组及解释边界         | `references/result-analysis.md` → Comparisons and Errors |
| `jmeter-stress-test/report-findings`               | 本地总结、证据与限制                         | `SKILL.md` → Report Findings                             |
| `jmeter-stress-test/mydigi-reference`              | 可选的连接方式、四类测试、合并模型和历史基线 | `references/mydigi.md`                                   |
| `mydigi-jmeter-notion-report/scope-and-sources`    | 目标页面、版本、测试族和数据来源             | `SKILL.md`                                               |
| `mydigi-jmeter-notion-report/stage-metrics`        | 已完成阶段、完整窗口 TPS 和组成部分核对      | `SKILL.md`                                               |
| `mydigi-jmeter-notion-report/error-analysis`       | 错误分组、主导错误占比与证据边界             | `SKILL.md`                                               |
| `mydigi-jmeter-notion-report/comparisons`          | 运行排序、最高共同阶段和版本变化             | `SKILL.md`                                               |
| `mydigi-jmeter-notion-report/notion-publishing`    | 页面更新、子内容保留与回读验证               | `SKILL.md`                                               |
| `mydigi-jmeter-notion-report/report-format`        | 摘要、详细表格、解释和来源版式               | `references/report-format.md`                            |
| `mydigi-jmeter-notion-report/final-checks`         | 计算一致性、保密和保存结果检查               | `SKILL.md`                                               |

### 原 JMeter 章节去向

| 原 `jmeter-mydigi-test/SKILL.md` 章节 | 新去向                                                                                                                  |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Subskills（Notion 分流）              | `jmeter-stress-test/report-findings`；原 Notion 材料保留，独立技能尚待实施                                              |
| Subskills（连接方式）                 | `jmeter-stress-test/scope-and-inputs` + `jmeter-stress-test/mydigi-reference`                                           |
| Select the Test Family                | `jmeter-stress-test/scope-and-inputs` + `jmeter-stress-test/mydigi-reference`                                           |
| Explain the Combined Execution Model  | `jmeter-stress-test/load-model` + `jmeter-stress-test/mydigi-reference`                                                 |
| Current Baseline                      | `jmeter-stress-test/mydigi-reference`（明确为 2026-08-06 历史基线）                                                     |
| Validate Safely                       | `jmeter-stress-test/inspect-the-plan` + `jmeter-stress-test/analyze-results` + `jmeter-stress-test/completion-evidence` |

## 文件清单与处理建议

| 现有文件                                           | 评估                                                                               | 整合建议                                                                            |
| -------------------------------------------------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `ekyc-deploy/SKILL.md`                             | 生命周期概览有用，但混合了常规部署、需要高权限的主机修复，以及历史环境状态。       | 作为 `ekyc-stack-deploy/SKILL.md` 的基础；将主机准备工作拆成独立技能。              |
| `ekyc-deploy/references/remote-access.md`          | 密钥保护和命令引用规则较好，但依赖本仓库中不存在的连接脚本。                       | 补充外部连接封装脚本的依赖说明，删除重复的 `cd` 示例后保留。                        |
| `ekyc-deploy/references/compose-and-registry.md`   | 检查与镜像拉取诊断有用，但将稳定步骤、固定标签和环境历史混在一起。                 | 保留操作步骤；固定镜像集合和已观察到的版本移到明确注明日期的基线章节或外部配置。    |
| `ekyc-deploy/references/deploy-and-healthcheck.md` | 包含部署、加密镜像身份、许可证、健康检查和记录维护等多个有价值但不同的主题。       | 拆分为 `encrypted-images-and-licensing.md` 和 `deployment-validation.md`。          |
| `ekyc-deploy/references/gpu-cdi.md`                | 主机准备操作手册较完整，涉及需要高权限的软件包、驱动和重启操作。                   | 移至 `ekyc-rhel-host-prep/references/nvidia-runtime.md`。                           |
| `ekyc-deploy/references/podman-storage.md`         | 主机存储迁移指导较完整，但存在破坏性操作风险。                                     | 移至 `ekyc-rhel-host-prep/references/container-storage.md`。                        |
| `ekyc-deploy/agents/openai.yaml`                   | 元数据与技能名称不一致。                                                           | 按最终的 `ekyc-stack-deploy` 技能重写。                                             |
| `jmeter-mydigi-test/SKILL.md`                      | 范围、执行模型说明和数据安全规则较好，但历史基线嵌在入口文件中。                   | 已提取为 `skills/jmeter-stress-test/`；MyDigi 专属内容放入 `references/mydigi.md`。 |
| `jmeter-mydigi-test/report-in-notion/SKILL.md`     | 是一套内容完整、可独立触发的流程，具有自己的输出要求和评估用例，并非普通参考文档。 | 提升为顶层 `mydigi-jmeter-notion-report`，使其必需的 JMeter 安全规则自包含。        |
| `report-in-notion/evals/evals.json`                | 对已完成阶段、对比有效性和安全错误报告的行为覆盖较好。                             | 保留在提升后的报告技能下，并补充下文列出的边界场景。                                |
| 两个 `agents/openai.yaml` 文件                     | UI 元数据有用。                                                                    | 名称、提示词和最终技能标识统一后再保留。                                            |
| `init.txt`                                         | 内容为空，没有提供指令或资源。                                                     | 整合时删除。                                                                        |

## 主要发现

### 1. 当前技能边界划分不均衡

`ekyc-deploy` 同时包含常规 Compose 操作、镜像仓库处理、加密镜像排障、许可证安装、Podman 存储迁移、NVIDIA 驱动安装和主机重启。这些工作在运维上有关联，但所需权限和失败后果差异很大。常规应用栈部署不应自动触发修改内核驱动或容器存储的操作手册。

建议划分为：

- `ekyc-stack-deploy`：检查、拉取、部署、重建和验证应用栈。
- `ekyc-rhel-host-prep`：存储迁移、NVIDIA 驱动／工具包安装配置、Docker 运行时配置和 CDI 修复。

当诊断确认主机前置条件存在问题时，应用栈技能可以转交主机准备技能处理，但不应擅自执行这些变更。

`report-in-notion` 的问题正好相反：它拥有独立的触发条件、外部依赖、输出格式和评估用例，却藏在另一个技能内部。提升为顶层技能后，其发现和测试方式会更加明确。

### 2. 稳定指令与历史事实混在一起

以下部分数值属于观察记录，而非长期有效的规则：

- 镜像版本和预期服务版本；
- 2026-08-06 的 JMeter 基线；
- 主机名、GPU UUID、驱动／内核版本，以及带时间戳的备份路径；
- 当前工作节点数量、运行列表和线程计划；
- 内部下载地址和镜像仓库地址。

这些事实具有参考价值，不应直接丢弃。应将其放入参考文档，标注为带日期的示例或基线，并要求使用前实时核实。入口指令应说明如何获取当前值。

“已验证可用”（known good）的描述必须同时注明观察日期和环境。使用 `latest` 等镜像标签时，如果没有镜像摘要（digest），就不能将其作为可复现的基线。

### 3. 本仓库缺少部分依赖

导入的技能依赖 `connect.ps1`、`connect.sh`、连接配置文件、特定远程路径，以及已连接的 Notion 工具。当前仓库没有这些连接封装脚本。其中一份参考文档还提到了不存在的 `whitelist.md`。

每个最终技能都必须声明前置条件，并说明条件不满足时如何处理。不要将凭据配置文件复制进本仓库。可以单独添加安全、可复用的连接封装脚本，或者明确说明该技能只能在提供这些脚本的项目内使用。

Notion 技能应明确：当 Notion 连接器或目标页面不可用时，应妥善暂停写入工作；不能暗示本地 Markdown 草稿等同于已经完成 Notion 更新。

### 4. 元数据存在命名与发现问题

`ekyc-deploy/agents/openai.yaml` 要求模型使用 `$rhel-podman-ekyc-deploy`，但文件头部元数据声明的是 `name: ekyc-deploy`。显示名称将技能限定为 RHEL Podman，而描述同时覆盖 Docker 和 Podman。这些标识需要统一为一个规范名称。

`report-in-notion` 过于通用，可能与其他报告技能重名。`mydigi-jmeter-notion-report` 的名称和触发边界更清晰。

根目录的 `SKILL.md` 继续专注于 `ai-skills` 仓库维护；项目 `AGENTS.md` 已更新，说明 `skills/<skill-name>/` 集合约定和通用 JMeter 技能。

### 5. 安全指导较好，但仍不完整

值得保留的现有控制措施包括：

- 不输出环境配置、授权值、密钥、请求载荷或响应正文；
- 修改前备份 Compose 文件和存储；
- 除非用户要求运行或变更，否则只进行只读检查；
- 区分配置的工作节点与有证据证明实际参与的工作节点；
- 将未完成的 JMeter 阶段作为诊断材料，而非性能基准；
- 不根据 HTTP 或连接症状作出缺乏证据的根因判断。

需要修正的事项：

- 更改状态的操作不能默认使用 `lhdnapp1`。只读探查可以使用默认目标，但部署、软件包安装、重启、存储迁移或许可证变更必须明确确定目标。
- 分开诊断与变更。涉及 `dnf install`、`reboot`、Compose 容器重建、存储迁移或文件替换的命令，需要明确授权和前置条件。
- 存储指南建议在没有容器时初始化干净的 graphroot（Podman 存储根目录），但这仍可能使原有镜像和卷失去关联。切换存储前，必须清点资源、核实备份、提供回滚说明并获得明确批准。
- 健康检查包被直接下载并执行。应固定版本或校验和，在执行前验证，并在运行记录中保留来源 URL。
- 固定的 100 GB 阈值应标注为运维策略或可配置的最低要求，不能作为普遍适用的技术事实。
- 只有在用户要求，或已约定为部署流程的一部分时，才创建远程记录，因为这属于额外的远程写入。

### 6. 内部一致性需要修复

eKYC 材料交替使用 Docker、Podman、无 root 权限命令和 `sudo docker`，却没有先确定实际容器引擎和权限模式。同时还出现了多套服务名称，例如 `ekyc_service`、`fastapi_app_a`、`ai_service_*` 等。整合后的技能应先获取实际生效的 Compose 服务名称和引擎配置，再选择命令。

参考文档重复描述了镜像仓库版本、可用空间规则、工作目录和健康状态预期。应将始终适用的安全规则保留在相应入口中，详细命令示例则只在一份参考文档中维护。

原 JMeter 技能对检查流程解释充分，但未完整定义执行保障措施。新 `jmeter-stress-test` 已增加独立的“用户要求运行”分支，覆盖目标确认、负载／阶段确认、工作节点可用性、输出路径冲突检查、中止条件和运行后数据收集。

## 建议的内容拆分

### `ekyc-stack-deploy`

主技能聚焦以下顺序：

1. 明确目标、部署目录、容器引擎、权限模式和请求的变更。
2. 检查 Compose 配置、当前容器、存储容量、镜像身份和备份。
3. 仅在变更获得授权后拉取镜像或部署。
4. 将已确认的存储／GPU 主机故障转交 `ekyc-rhel-host-prep`。
5. 验证 Compose 状态、日志、GPU 使用情况（如适用）、许可证是否可被应用读取、应用端点和 eKYC 业务流程检查结果。
6. 报告具体变更、验证证据和仍未确定的事项。

加密镜像和许可证处理与应用镜像直接相关，因此保留在此技能中。

### `ekyc-rhel-host-prep`

仅在诊断确认需要，或用户明确要求主机准备时触发。技能应从只读检查开始，并按引擎分支处理：

- Podman graphroot 检查或迁移；
- Docker data-root／运行时检查；
- NVIDIA 驱动兼容性；
- NVIDIA Container Toolkit 和 CDI 生成；
- 重启及重启后验证。

每条变更路径都需要证明具备回滚条件。主机特有的 UUID 和过去成功使用的软件包版本应放在注明日期的参考文档中，不应写成规范性指令。

### `jmeter-stress-test`

已实现为通用 JMeter 压测技能，支持本地和分布式测试。目标、JMX／runner、负载、工作节点和结果路径由当前项目确定；不再默认 MyDigi 或 `jmetermaster`。保留分布式线程语义、安全 JTL 解析和证据边界，增加获授权的执行分支及中止条件。MyDigi 目录、合并计划说明和 2026-08-06 基线放在可选的 `references/mydigi.md`；通用结果分析放在 `references/result-analysis.md`。Notion 发布仍属于独立报告技能的建议范围。

### `mydigi-jmeter-notion-report`

保留已完成阶段的判定规则、完整时间窗口的 TPS 计算、相同阶段对比、安全错误分组、Notion 更新行为和最终验证。复制少量必需的 JMeter 保密与证据规则，使该技能单独安装时仍可正常使用，不依赖 `../SKILL.md`。

将较长的报告大纲和表格结构移至 `references/report-format.md`，入口文件聚焦决策规则和必需的验证步骤。

## 评估用例缺口

在认定整合完成之前，应补充评估用例。

针对 `ekyc-stack-deploy`：

- 部署请求未指定主机时，不得修改默认主机；
- 加密镜像标签过期时，必须先验证镜像身份／摘要，再考虑密钥变更；
- 许可证错误不得导致许可证或密钥内容泄露；
- GPU 故障应转交主机准备流程，而非立即安装驱动；
- 下载的健康检查文件必须验证后才能执行。

针对 `ekyc-rhel-host-prep`：

- 存在活动容器时，存储迁移必须在破坏性操作前停止；
- 如果 `/home` 位于同一文件系统，不得将迁移到该目录描述为增加容量；
- 安装驱动前必须核实操作系统、GPU、内核软件包、软件源，以及回滚／重启安排；
- Docker 运行时故障和 Podman CDI 故障不能采用同一种修复方式。

针对 `jmeter-stress-test`：

- 区分每个工作节点的线程数与总线程数；
- 没有证据时，不得声称工作节点实际参与；
- 正确解析带引号的 CSV 字段；
- 仅要求检查时，不得启动测试；
- 将零错误和高延迟作为两个独立发现。

针对 `mydigi-jmeter-notion-report`，保留现有三个评估用例，并增加：

- Notion 连接器缺失，或目标页面不明确；
- 现有页面包含必须保留的子内容；
- `timeSummary.csv` 与 JTL 数据不一致；
- 合并后各组成部分的 TPS 经四舍五入后，仍需与整体 TPS 核对一致。

## 建议的整合顺序

1. 建立 `skills/<skill-name>/` 集合结构，并更新项目架构文档。
2. 将 Notion 报告技能提升为顶层技能，修正所有技能／代理标识。
3. 从 `ekyc-deploy` 中拆出 `ekyc-rhel-host-prep`。
4. 将其余两个入口重写为简洁的任务分流指引，并重新组织参考文档。
5. 补充缺失的评估用例集，验证元数据、链接、JSON 和独立阅读时的可理解性。
6. 只有当每个源章节都有明确记录的去向，且整合后的技能通过评估后，才归档或删除 `existing_skills/`。

## 整合验收标准

满足以下条件时，整合才算完成：

- 每种用户意图都明确对应一个技能；
- 每个技能都能被独立发现和理解；
- 目录名、文件头部的技能名称、UI 元数据和默认提示词一致；
- 没有技能依赖未声明的本地脚本、缺失的参考文档、凭据文件或连接器；
- 当前状态通过实时检查获取，历史值明确注明日期；
- 只读诊断与已获授权的变更分开；
- 高权限和破坏性操作路径包含前置条件、备份／回滚和验证；
- 密钥和私有结果数据持续受到保护；
- 所有内部链接和评估文件均通过验证；
- 停用原始材料不会丢失其中独有的指导内容。

## 最终建议

按四个技能进行整合，避免直接拼接内容。保留运维知识，并围绕触发意图和风险边界重新组织。最高优先级的修正项是：eKYC 元数据不一致、写入时使用默认主机的危险行为、未声明的连接封装脚本依赖、下载后未经验证的健康检查脚本，以及将嵌套的 Notion 报告技能提升为独立技能。
