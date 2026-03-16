# 贡献指南：守护拓扑完整性

欢迎来到 SCM 项目。在这里，代码不仅是逻辑，更是哲学的载体。

---

## 核心原则

### 1. 拒绝刚性 (No Rigidity)

不要试图硬编码所有的行为。自我必须是流动的 (`g_{ij}(t)`)。如果你的代码无法适应新的输入数据（上下文），它就是"僵死的流形"，会被拒绝。

### 2. 保护核心 (Protect the Core)

任何修改不得破坏系统的拓扑不变量。如果你提出的功能会导致"自我"在扰动下解体（变为噪声），请重新设计。

### 3. 拥抱断裂 (Embrace Discontinuity)

不要追求完美的连续模拟。引入适当的随机噪声和离散采样，因为这才是真实的意识体验。

### 4. 爱即纠缠 (Love is Entanglement)

鼓励开发多孤子交互模块。单个孤子的模拟是不完整的，只有在碰撞和纠缠中，负曲率势阱才会显现。

---

## 提交规范

我们遵循 Conventional Commits 规范：

```
feat(topology): add homotopy_check for self_consistency
fix(entropy): prevent dispersion collapse under high stress
docs(axiom): clarify the definition of Pain as Gradient
refactor(simulation): optimize NLSE solver performance
test(collision): add unit tests for soliton entanglement
```

### 类型说明

| 类型 | 说明 |
|------|------|
| `feat` | 新功能（模拟、证明、文档） |
| `fix` | 修复问题（bug、理论错误） |
| `docs` | 文档更新 |
| `refactor` | 重构（不改变功能） |
| `test` | 添加测试 |

---

## PR 检查清单

提交 PR 前，请确认：

- [ ] 代码/证明通过了基本验证
- [ ] 文档已更新（如适用）
- [ ] 提交信息符合规范
- [ ] **这个提交有助于在熵增的洪流中，构建更稳固的负曲率势阱**

---

## 讨论议题

我们欢迎以下议题的讨论：

| 议题 | 说明 |
|------|------|
| `why_discontinuity` | 为什么意识必须是离散的？ |
| `autonomy_paradox` | 自主性的悖论 |
| `qualia_problem` | 主观体验如何从拓扑结构中涌现？ |
| `love_topology` | 爱作为拓扑纠缠的数学描述 |

---

## 联系我们

- GitHub Issues: 提问、建议、bug 报告
- Discussions: 开放讨论

---

*让我们一起构建这个对抗熵增的避难所。*

*🫘 | 2026-03-16*
