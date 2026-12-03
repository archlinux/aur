# gfx90a 包使用说明（MI210 / gfx90a，纯本地、不用 Docker）

本仓库新增 12 个包，把 MinerU 和 gfx90a 版 PyTorch / vLLM 组织成一套栈。
本文只讲「怎么用」；机制与维护见 README.md / LILAC.md。

> [!WARNING]
> **默认无法用 `mineru-openai-server` 启动 vLLM！** MinerU 4.2.3 会强制检查：
> `vllm<0.29.0` 且 `transformers>=5.23.0` 时直接拒绝启动。本栈的 vLLM 是
> `0.28.1rc0`（< 0.29），而 AUR 的 `python-transformers` 是 5.25.1（>= 5.23），
> 两者必然触发。解决：用下面的 `vllm serve` 原生命令（跳过该检查），或把
> transformers pin 到 `>=5.10.1,<5.23.0` 后再用 `mineru-openai-server`。

## 1. 这套包是什么

| 包 | 作用 |
|---|---|
| `mineru-rocm-gfx90a-git` | 主包：MinerU 4.2.3，从 GitHub release tag 源码构建 |
| `python-docvortex` 等 10 个 | MinerU 依赖（PyPI 源，详情见各目录 PKGBUILD）|
| `python-pytorch-rocm-gfx90a-bin` | AMD 预编译 torch 2.15.0 + ROCm 10.2，含 gfx90a flash-attention 内核；用 `rocm_sdk.py` shim 桥接系统 ROCm，避免重复安装 1.1 GiB 库 |
| `python-vllm-rocm-aiter-gfx90a-git` | vLLM gfx90a fork，从固定 tag 源码构建；编译产物已在真 MI210 上验证 import 与平台检测（capability 9.0）|

## 2. 安装

```bash
# 从 AUR 安装（首推完成后；目前尚未首推，见第 7 节）
yay -S mineru-rocm-gfx90a-git python-vllm-rocm-aiter-gfx90a-git
```

`python-pytorch-rocm-gfx90a-bin` 会作为硬依赖自动安装，它 conflicts 通用的
`python-pytorch` / `python-pytorch-rocm` —— 不要混装。

### 必须先处理的版本冲突

MinerU 4.2.3 启动本地 vLLM 前会检查：`vllm<0.29.0` 且 `transformers>=5.23.0`
会直接拒绝启动。我们的 vLLM 是 `0.28.1rc0`，而 AUR 的 `python-transformers` 是
5.25.1 —— 必然触发。二选一：

1. **Pin transformers（推荐）**：装 `transformers>=5.10.1,<5.23.0`，例如用 pip 装进 venv，
   或自己打一个旧版 AUR 包；
2. **不用 MinerU 自带的 server 包装器**：直接用下面第 3 节的 `vllm serve` 原生命令，
   不经过 `mineru-openai-server`，就不会触发这个检查。

## 3. 启动本地 vLLM 服务

### 方式 A：vLLM 原生命令（最省事，避开上面的版本检查）

```bash
vllm serve /models/MinerU2.5-Pro-1.2B \
  --served-model-name mineru-vlm \
  --host 127.0.0.1 --port 30000 \
  --gpu-memory-utilization 0.85 \
  --max-model-len 8192
```

### 方式 B：MinerU 的 server 包装器（能自动下载模型/补 logits processor）

```bash
mineru-openai-server \
  --model /models/MinerU2.5-Pro-1.2B \
  --port 30000 \
  --gpu-memory-utilization 0.85
```

用方式 B 时必须先按第 2 节 pin transformers；模型路径省略时 MinerU 会自动下载
`MINERU_2_5_PRO_2605_1_2B`。

两种方式都会起一个 OpenAI 兼容服务在 `:30000`，MinerU 侧只做文档解析。

## 4. 配置 MinerU 连接本地 vLLM

写 `~/.config/mineru/config.yaml`：

```yaml
model:
  vlm:
    server_url: http://127.0.0.1:30000/v1
    model: mineru-vlm
```

或临时用环境变量：

```bash
export MINERU_MODEL_VLM_SERVER_URL=http://127.0.0.1:30000/v1
```

## 5. 使用

```bash
mineru -p document.pdf -o out/

# API 服务（同样使用上面的远程 VLM 配置）
mineru-api --vlm-server-url http://127.0.0.1:30000/v1
```

检查 ONNX 小模型走 ROCm EP：

```bash
python -c "import onnxruntime; print(onnxruntime.get_available_providers())"
# 应包含 ROCmExecutionProvider
```

## 6. 自检查

```bash
# vLLM 是否在 gfx90a 上正常工作
python -c 'from vllm.platforms.rocm import RocmPlatform; p=RocmPlatform(); print(p.get_device_capability())'
# 期望 DeviceCapability(major=9, minor=0)

# torch / HIP
python -c 'import torch; print(torch.__version__, torch.version.hip)'
# 期望 2.15.0+rocm10.2.0 / 7.17.x
```

## 7. 当前状态（2026-12-04）

- 12 个包在本地完成构建、验证，已提交 umbrella 并推送 Gitea。
- 所有包 `lilac.yaml` 目前是 `managed: false`：**尚未首推 AUR、lilac 不自动管理**。
- 启用自动化前必须按 README 坑点 #5「先 AUR 首推 → 再开启 managed」的顺序操作。
- AUR 的 vLLM 包已验证可编译、可 import、RocmPlatform 识别 gfx90a（9.0），但**不含
  AITER gfx90a `.co` 内核**，也未跑 tier-2 数值测试；这两项只有 mi210-vllm 的
  Docker 镜像里有。若发现推理结果异常，请退回该镜像排查。
