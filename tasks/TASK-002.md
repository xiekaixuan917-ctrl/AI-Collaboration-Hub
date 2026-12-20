# TASK-002：免费优先的多 AI 协作系统（提案）

- **task_id**：TASK-002
- **title**：构建免费优先、动态分工的多 AI 协作系统
- **goal**：建立人工交接与自动化编排并行的多 AI 工作流；按任务能力动态分配协调者、执行者、主审核者、反方审核者和整合者。
- **context**：PR #2；与 PR #1 提出的任务记录规范对齐。此文件位于功能分支，仅为待 Owner 接受的任务草案，不是 main 上的正式任务记录。
- **deliverables**：多 AI 架构文档、免费优先 Provider 路由、每次单独授权的 DeepSeek 调用、离线测试、iPhone 操作说明。
- **acceptance_criteria**：
  1. 人工交接模式无需 API 密钥即可使用。
  2. 自动化模式使用统一 Provider adapter，并有 mock/offline tests。
  3. DeepSeek 仅在手动 workflow_dispatch 明确勾选且密钥存在时调用。
  4. 选择 DeepSeek 不得静默回退到 OpenRouter 或其他 Provider。
  5. 发送外部模型前阻止常见疑似凭据输入；输出和错误信息进行尽力脱敏；不把任务原文写入公开 artifact。
  6. 不提交凭据；Secrets 配置和受保护 Environment 必须由 Owner 独立核实。
  7. 所有自动化结果先进入 artifact/staging，不得自动合并或发布。
  8. 每项任务按证据质量、能力、可用性、上下文、数据边界和费用动态选择 AI 角色；执行者不得独自审核自己的交付。
  9. 明确记录未验证项、模型/费用、测试结果和独立性限制。
- **proposed_assignees**：ChatGPT（架构与实现）、Owner（账户设置与审批）、可用 Provider（按任务动态分配）。
- **proposal_status**：awaiting_owner_acceptance
- **risk**：high
- **created_at**：2026-12-20
- **updated_at**：2026-12-20
- **baseline_sha**：main 当前基线以 PR 元数据为准
- **blockers**：Owner 尚未接受此草案为正式任务；Provider 账户、配额、数据使用条款及 GitHub Secrets/Environment 实际配置尚未独立验证。

## History
- **2026-12-20 | ChatGPT | 提案整理**：发现原草案位于 tasks/pending/MULTI-AI-001.md，与 PR #1 提出的 tasks/TASK-编号.md 权威记录规范冲突。将本文件整理为 TASK-002 草案；仅在 Owner 接受并合并后成为正式任务记录。
- **2026-12-20 | ChatGPT | 实施记录**：PR #2 已添加免费优先 Provider 路由、单次 DeepSeek 授权、动态角色定义、离线测试和凭据拦截/脱敏。当前实现仍是基础编排器，不代表 Claude、Gemini、Qwen 等已自动接入。

