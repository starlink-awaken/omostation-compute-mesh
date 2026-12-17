#!/usr/bin/env bash
# Compute Mesh 入口演示。
# 运行：cd omostation-compute-mesh && uv run bash examples/compute_mesh_demo.sh
set -euo pipefail
uv run compute-mesh --help | head -30
