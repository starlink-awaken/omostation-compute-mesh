---
title: README
type: doc
status: active
last-reviewed: 2026-12-16
---

# Compute Mesh

🌐 [简体中文](README.zh.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributing](https://img.shields.io/badge/TRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Security](https://img.shields.io/badge/security-policy-blue.svg)](SECURITY.md)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![uv](https://img.shields.io/badge/uv-package%20manager-purple.svg)](https://docs.astral.sh/uv/)

> L1 · eCOS 算力网格 —— 算力发现、聚合、调度与 Worker 管理。


> 📖 **上手**：[`docs/GUIDE.md`](docs/GUIDE.md) · ▶️ **可运行示例**：[`examples/`](examples/)

## What It Owns

L1 运行时基础设施的算力抽象层：

- **算力发现** —— 自动探测可用计算节点（本地 / 远程 / 云端）
- **算力聚合** —— 统一资源视图，跨节点聚合 CPU / GPU / 内存
- **调度分配** —— 基于负载与优先级的任务分配
- **Worker 管理** —— 生命周期、心跳监测、故障恢复

## Installation

```bash
uv sync
```

Requires Python 3.10+（见 `pyproject.toml`）。

## Quick Start

```bash
uv run pytest tests/ -q
```

## Key Surfaces

- `src/compute_mesh/` —— 发现 / 聚合 / 调度 / Worker 管理
- `tests/`
- `pyproject.toml`

## Documentation

- Developer guide: [`AGENTS.md`](AGENTS.md) · AI context: [`CLAUDE.md`](CLAUDE.md) · [ARCHITECTURE.md](ARCHITECTURE.md)

## SSOT Rules

运行态事实、计数、端口与健康读数不在此维护，以源码与 workspace registry 为准。

## Project Governance

- [Contributing](CONTRIBUTING.md) · [Security Policy](SECURITY.md) · [Changelog](CHANGELOG.md)
- [License](LICENSE) · [Code of Conduct](CODE_OF_CONDUCT.md)

## Getting Help

- [Architecture Overview](ARCHITECTURE.md) · [AGENTS.md](AGENTS.md)

---

## 项目状态 (动态数据)

| 指标 | 权威读源 | 说明 |
|------|----------|------|
| 版本 | `pyproject.toml` → `[project.version]` | 以 pyproject.toml 为准 |
| 源文件数 | `find src -name "*.py" \| wc -l` | 以实际文件为准 |
| 测试文件数 | `find tests -name "*.py" \| wc -l` | 以实际文件为准 |
