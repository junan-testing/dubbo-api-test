# 贡献指南

## 提交规范

采用 Conventional Commits：

```text
<type>(<scope>): <subject>
```

- 常用 type：`feat`、`fix`、`docs`、`refactor`、`test`、`chore`、`revert`
- `scope` 可选，如 `script`、`data`
- 描述使用中文，不超过 50 字，结尾不加句号
- 一次提交只做一件事

## 分支管理

- `master`：主分支，保持可运行
- `feature/<简述>`：新功能
- `fix/<简述>`：缺陷修复
- `docs/<简述>`：文档调整
- 通过 Gitee Pull Request 合并到 `master`
- 发布使用语义化版本标签 `vX.Y.Z`

## 约定

- 不提交 `.idea/`、`__pycache__/` 等生成文件
- 不提交真实服务地址、账号等敏感信息
- 新增脚本或服务封装后同步更新 README
