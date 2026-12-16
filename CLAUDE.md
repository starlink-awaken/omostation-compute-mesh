---
type: ssot
owner: governance-team
last_updated: 2026-12-16
last-reviewed: 2026-12-16
lifecycle: entry
status: active
---

# CLAUDE.md — Compute Mesh

> eCOS 算力网格 —— 算力发现 / 聚合 / 调度 / Worker 管理

## Context

- Stack: Python / uv / pytest
- Responsibility: eCOS 算力网格 —— 算力发现 / 聚合 / 调度 / Worker 管理

## Commands

```bash
uv run pytest tests/ -q
uv run python -m compute_mesh --help
```

## Key Files

```
src/compute_mesh/
tests/
pyproject.toml
```

## Always Do

- 改动前读相关源码与测试；跑项目本地测试。
- 保持文档 frontmatter 的 `last_updated` 与实际一致。

## Never Do

- 不提交密钥/个人身份/绝对本机路径。
- 不绕过 git hooks。

## Resources

- [README.md](README.md) · [AGENTS.md](AGENTS.md) · [ARCHITECTURE.md](ARCHITECTURE.md)
