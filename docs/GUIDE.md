# Compute Mesh 引导与使用手册

> 算力网格：算力发现 / 聚合 / 调度 / Worker 管理。

## 这是什么

Compute Mesh 把分散的算力（本地、边缘、远端）统一成可发现、可聚合、可调度的资源面，
并提供 Worker 生命周期管理。

## 安装

```bash
uv sync
```

## 快速开始

```bash
uv run compute-mesh --help
uv run compute-mesh-mcp --help
```

## 命令参考

| 入口 | 用途 |
|---|---|
| `compute-mesh` | 算力网格 CLI |
| `compute-mesh-mcp` | MCP 服务 |

## 示例

- [`../examples/compute_mesh_demo.sh`](../examples/compute_mesh_demo.sh)

## 延伸阅读

- [README.md](../README.md) · [../ARCHITECTURE.md](../ARCHITECTURE.md)
