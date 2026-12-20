# TASK-001：修订双 AI 任务交接协议至 v1.2.1

- **task_id**：TASK-001
- **title**：修订双 AI 任务交接协议并统一仓库说明
- **goal**：根据 Claude 第二轮审查及后续复核，修复影响协议可执行性的 P1 问题、审查 SHA 循环依赖和审查身份记录，并统一 README 导航。
- **context**：PR #1；Claude 第二轮报告审查 head SHA 66286aa9bfb9a647f74d558b7825d5f3d00ce8df，协议文件 SHA dc4235282386482b22477822ca05010abdcbd881。
- **deliverables**：docs/AI_HANDOFF_PROTOCOL.md v1.2.1；根 README 和目录 README 更新；本任务记录；Claude 第二轮审查记录。
- **acceptance_criteria**：
  1. 明确 main 是任务权威副本、Owner 分配和并发处理规则。
  2. 定义 in-review 状态及状态转移。
  3. 审查结论绑定完整 head SHA，head 变化必须补审。
  4. 定义 P0-P3、通过/有条件通过/不通过及条件关闭要求。
  5. 定义执行者与审查者的写入白名单及 GitHub 护栏核对清单。
  6. 扩充跨 AI/外部内容提示注入处理和令牌管理基线。
  7. README 与协议保持一致并指向规范文件。
  8. 第三轮审查针对最终 head SHA 进行。
- **assignee**：ChatGPT
- **status**：in-review
- **risk**：high
- **created_at**：2026-12-16
- **updated_at**：2026-12-20
- **baseline_sha**：9be15a101a962da9eda0cd6bd9970e1fba5a31d3
- **protocol_file_sha**：26a8a9a83b249fcb95463a9359230f754fafe846
- **blockers**：第三轮独立审查尚未完成；main 分支保护规则详情、连接器令牌实际权限和邮箱隐私设置无法由当前连接器独立验证，须由 Owner 在合并前检查。审查报告不得写入被审 PR head 分支，以免使其自身审查 SHA 失效。
 
## History

- **2026-12-21 | ChatGPT | 协议修正**：将协议升级至 v1.2.1，规定审查报告必须由审查者身份通过绑定 commit 的 GitHub Review 或独立审查分支/PR提交，禁止写入被审 PR head；明确 Owner 转录的 AI 报告不等于该 AI 的 GitHub Review。

- **2026-12-16 | Owner → ChatGPT | 授权修订**：Owner 指示继续处理 Claude 第二轮审查意见。授权范围为 PR #1 的功能分支修订；不包含合并 PR、修改 main、变更仓库设置或凭据。
- **2026-12-16 | ChatGPT | 基线核验**：确认任务基线 main SHA 为 9be15a101a962da9eda0cd6bd9970e1fba5a31d3；审查报告针对旧 head 66286aa9bfb9a647f74d558b7825d5f3d00ce8df。
- **2026-12-16 | ChatGPT | 修订交付**：按 Claude 第二轮发现修订协议至 v1.2.0，并更新 README 导航和历史说明。最终 head SHA 待提交后补录；本任务仍待 Claude 第三轮审查和 Owner 决定。
- **2026-12-20 | ChatGPT | 状态核验（历史快照）**：当时核对的 PR head SHA 为 `92f67e58579d4f40d7a7fb881e06f8286662f9de`，协议文件 SHA 为 `87599ea166a2f369853bad84cde029c37df419d0`。该 head 值仅为历史快照，不代表当前 head；当前 head 以 GitHub PR 元数据为准。当前未发现任何 GitHub Review 提交；Claude r2 只针对旧 SHA，不能作为 v1.2.0 的有效审查。
- **2026-12-20 | ChatGPT | 本轮核验（更新前快照）**：更新前读取到 PR #1 head SHA `35177673bf52268ae2986350915efeca358caa3f`。为避免任务记录中的 head SHA 在后续提交后过期，当前 head 不再作为静态字段维护；以 PR 元数据和每轮审查报告中的 SHA 为准。PR #1 仍 open/blocked，等待独立第三轮审查与 Owner 后续决定。
