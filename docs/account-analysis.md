# 「AI组织进化论」内容画像与来源索引

> 参考样本：[豪！英伟达AI人才薪酬曝光…](https://mp.weixin.qq.com/s/9LhRJKFHbdzq8nU8z-hPrA)

## 账号定位

面向 **管理者、HR/OD、技术负责人、数字化转型负责人**，核心叙事是：

- AI 落地的瓶颈在 **组织**，不在单点工具
- 人是「终极变量」，管理者是「关键杠杆」
- 从 **解读全球一手信息** → **提炼可执行的组织启示** → **导流课程/社群**

## 内容类型（四类）

| 类型 | 标题特征 | 结构特征 | 占比（目测） |
|------|----------|----------|--------------|
| **快讯解读型** | 「豪！」「曝光」+ 大厂名 + 数字 | 外媒/政府数据 → 对比分析 → 「几点思考」→ 原文链接 | 高（样本文即此类） |
| **框架拆解型** | 「案例PPT｜」「一文说透」「含PPT」 | 咨询/大厂框架分节 → 配图/表格 → 落地建议 | 高（文末推荐链可见） |
| **组织范式型** | 「认知型组织」「AI原生团队」「智能体组织」 | 概念定义 → 案例 → 与传统组织对比 | 中 |
| **人才与协同型** | 「人机协同」「培养人才」「如何领导AI和人」 | 角色/模式枚举 → 流程图 → 管理者行动清单 | 中 |

## 写作风格要点

1. **标题**：情绪词（豪/重磅）+ 主体 + **具体数字**（47万、39万、2-5人管50-100 Agent）
2. **开篇**：一句 **设问式 H1**（「公司靠什么维持领先？」），再交代 **「昨天 X 发布」**
3. **正文**：短段落、口语化连接；关键数字 **单独成段**；英文岗位名后附中文
4. **升华**：固定栏目 **「几点思考」**，四条左右，面向中国企业管理者
5. **收尾**：`信息地址` 原文链接；关注引导；**课程软广**；**往期推荐阅读**（互链）

## 背后引用来源（项目索引）

结构化配置见 [`config/sources.json`](../config/sources.json)。

### P0 — 流水线必接

| 来源 | 用途 |
|------|------|
| [Business Insider](https://www.businessinsider.com/) | 科技商业快讯、薪酬与战略 |
| [U.S. DOL H-1B Performance Data](https://www.dol.gov/agencies/eta/foreign-labor/performance) | 可验证的岗位薪资与招聘量 |
| [McKinsey — The Agentic Organization](https://www.mckinsey.com/capabilities/people-and-organizational-performance/our-insights/the-agentic-organization-contours-of-the-next-paradigm-for-the-ai-era) | 智能体组织五支柱、团队规模数据 |

### P1 — 框架/PPT 类主力

| 来源 | 用途 |
|------|------|
| [BCG AI-First Organization PDF](https://media-publications.bcg.com/AI-First-Organization.pdf) | AI 优先组织蓝图 |
| Google Cloud Agent 案例库（185/321 案例） | 六大场景、行业落地图谱 |
| Google Agents 白皮书 / Vertex AI | 人机协同与 Agent 架构 |

### P2 — 补充与选题

OpenAI/Anthropic/NVIDIA 官方信息、HBR 管理文章、DeepSeek 组织讨论、中文科技媒体二次解读等。

## 自动化工作流建议

```mermaid
flowchart LR
  A[P0/P1 来源监控] --> B[摘要+关键数据抽取]
  B --> C[风格化撰稿]
  C --> D[封面图 gpt-image-2]
  D --> E[Markdown/HTML 排版]
  E --> F[人工审核发布]
```

详见 [`workflow/README.md`](../workflow/README.md) 与示例脚本。
