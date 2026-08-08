# GitHub Engineer Demo

这是一个专门用于演示 [GitHub Engineer](https://github.com/frankfika/GitHubEngineer) 自动修复流程的轻量仓库。

仓库刻意保持简单：零运行时依赖、测试快速、每个 Issue 相互独立。适合展示：

1. 添加 GitHub 仓库并读取 Issue
2. 选择任务并启动自动修复
3. 实时查看读取代码、修改和验证过程
4. Review 完整代码 diff
5. 选择继续调整、暂不提交或创建修复 PR

## 推荐演示

优先选择带有 `demo-ready` 和 `good first issue` 标签的开放 Issue。每个任务都给出了明确的验收示例，通常只需要修改一个模块并补充少量测试。

## 本地验证

```bash
python -m pytest -q
```

## 项目结构

```text
src/demo_toolkit/   小型文本和数值工具
tests/              快速单元测试
```

> 这是演示仓库，不包含真实业务数据或密钥。
