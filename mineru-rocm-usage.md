# mineru-rocm 使用说明（ROCm python 栈，纯本地、不用 Docker）

MinerU 主包与其 AUR 依赖、ROCm 版 PyTorch / vLLM，以及 AMD 官方 ROCm
Python wheel 层共同构成这套栈。本包 GPU 架构无关：torch 栈由虚拟元包
`python-pytorch-rocm-arch-bundle` 的实现提供，ROCm Python 层由
`python-rocm-arch-bundle` 的实现提供，安装时按你的 GPU 选择具体实现即可。
本文只讲「怎么用」；机制与维护见 README.md / LILAC.md。
以下步骤是通用流程；文中出现的 gfx90a 包名仅为「已实测实现」的示例，
换成其它架构的实现同样适用。

> [!WARNING]
> **MinerU 的本地 in-process vLLM 引擎当前不可用（版本检查拦截）！**
> MinerU 4.2.3 在启动本地引擎前做纯元数据检查：`vllm<0.29.0` 且
> `transformers>=5.23.0` 时直接拒绝。本栈的 vLLM 是 `0.28.1rc0`（< 0.29），
> 而 AUR 的 `python-transformers` 是 5.26.0 —— 必然触发。受影响的只有
> MinerU 自己拉起引擎的路径（`mineru-openai-server`、无 server_url 的本地
> 引擎档）；**外部 `vllm serve` + HTTP 的路径不经过这个检查**（模型与
> tokenizer 都活在 vLLM 进程里，MinerU 只发 OpenAI 请求），是本文推荐且
> 实测可用的方式。不要强行让该组合成立：耦合点在 MinerU 注入 vLLM 的
> custom logits processors（终止符压制），transformers 5.23 改了其依赖的
> tokenizer 接口，强行启动的风险是输出不闭合/重复这类静默错误，而非报错。
> 若确需 in-process 引擎，把 transformers pin 到 `>=5.10.1,<5.23.0`。

> [!WARNING]
> **parse server 必须禁用 transformers 的 hub-kernels 联网拉取**：
> transformers 5.x 默认启用 `USE_HUB_KERNELS`（运行时从 huggingface.co 拉
> kernel 包）。本机网络不可达时会以 `model_preload_failed: [Errno 9] Bad
> file descriptor` 失败。在启动 doclib / parse server 的环境里设置
> `export USE_HUB_KERNELS=0`（实测 parse server 20 秒内就绪）。

## 1. 这套包是什么

本包 GPU 架构无关。下表列名带 `gfx90a` 的包只是**已实测的一种实现示例**；
换成其它 GPU 架构对应的 `python-pytorch-rocm-<arch>` /
`python-rocm-<arch>` / vLLM 实现，流程完全一致。

| 包 | 作用（以 gfx90a 实现为例） |
|---|---|
| `mineru-rocm`（本包） | MinerU 主包，从 GitHub release tag 源码构建；依赖虚拟 `python-pytorch-rocm-arch-bundle`，torch 栈由所选实现提供 |
| `python-docvortex` 等依赖包 | MinerU 依赖（PyPI 源，详情见各目录 PKGBUILD）|
| `python-pytorch-rocm-gfx90a` | torch 栈实现示例：AMD 预编译 torch 2.15.0 + ROCm 10.2，含对应架构的 flash-attention 内核；ROCm 原生库由 ROCm Python wheel 层提供（自足运行，无需 /opt/rocm）|
| `python-rocm-gfx90a` | AMD 官方 ROCm Python wheel 层实现示例 `rocm[libraries,device-<arch>]==10.2.0`：捆绑宿主库 + 对应架构 GPU 内核 + **可导入的 amdsmi 绑定**（从官方 sdk wheel 的 `share/amd_smi/amdsmi` 暴露；vLLM 平台检测与 torch ROCm 路径都 `import amdsmi`）|
| `python-kernels` | transformers 5.x 的 hub-kernels 集成依赖（官方 python-transformers 不带，缺失时 transformers 直接拒绝加载模型）|
| `python-vllm-rocm-arch-bundle`（实现示例：`python-vllm-rocm-aiter-gfx90a-git`） | vLLM ROCm 栈（按 GPU 架构构建的 fork，从固定 tag 源码构建）；示例实现已在真机上验证 serve + 端到端解析 |

注意：amdsmi 可导入模块统一由所选的 `python-rocm-arch-bundle` 实现提供；
本栈不需要 /opt/rocm 原生栈（已不在此依赖链上）。

## 2. 安装

```bash
yay -S mineru-rocm
# 可选：本地 vLLM 引擎（虚拟元包，pacman 会列出可选实现，按 GPU 架构选对应版本）
yay -S python-vllm-rocm-arch-bundle
```

某个 `python-pytorch-rocm-<arch>` 实现会作为虚拟依赖自动安装（虚拟元包
`python-pytorch-rocm-arch-bundle` 由各架构实现 provides），它 conflicts 通用的
`python-pytorch` / `python-pytorch-rocm` 等官方 torch 变体 —— 不要混装。

### 必须先处理的版本冲突

只有走 MinerU 的本地 in-process 引擎才会触发 `vllm<0.29.0` +
`transformers>=5.23.0` 的硬检查（详见文首 WARNING）。二选一：

1. **Pin transformers（用 in-process 引擎时）**：装 `transformers>=5.10.1,<5.23.0`，
   例如用 pip 装进 venv，或自己打一个旧版 AUR 包；
2. **外部 vLLM 服务（本文主推，已实测）**：直接用第 3 节的 `vllm serve`
   原生命令，MinerU 走 HTTP，不触发该检查。

## 3. 启动本地 vLLM 服务

先下载模型（约 2.2 GiB，modelscope 源对本机网络最快）：

```bash
MINERU_MODEL_SOURCE=modelscope mineru-kit models download --tier standard
```

模型落在 `~/.mineru/models/MinerU2.5-Pro-2605-1.2B/`。

### 方式 A：vLLM 原生命令（推荐，避开版本检查）

```bash
vllm serve ~/.mineru/models/MinerU2.5-Pro-2605-1.2B \
  --served-model-name mineru-vlm \
  --host 127.0.0.1 --port 30000 \
  --gpu-memory-utilization 0.85 \
  --max-model-len 8192
```

启动约 90 秒。就绪判定：`curl -s localhost:30000/v1/models` 返回 200。

关于 `--gpu-memory-utilization`：vLLM 启动即**永久预占**该比例显存
（0.85 × 64 GiB ≈ 54 GiB）。这个 1.2B 模型权重仅 ~2.4 GiB、8192 ctx 的
KV cache 很小，**0.5（~32 GiB）已绰绰有余**；0.85 是独占整卡的取法。
若同卡还要跑其他 GPU 负载（onnxruntime 小模型、funasr 等），务必调低，
否则其他进程会 OOM。

### 方式 B：MinerU 的 server 包装器（当前不可用，见文首 WARNING）

```bash
mineru-openai-server \
  --model ~/.mineru/models/MinerU2.5-Pro-2605-1.2B \
  --port 30000 \
  --gpu-memory-utilization 0.85
```

用方式 B 必须先按第 2 节 pin transformers；模型路径省略时 MinerU 会自动下载
`MINERU_2_5_PRO_2605_1_2B`。

## 4. 配置 MinerU 连接本地 vLLM

写 **`~/.mineru/config.yaml`**（MINERU_HOME 下；注意不是
`~/.config/mineru/`，那是无效路径）：

```yaml
model:
  vlm:
    server_url: http://127.0.0.1:30000/v1
    model: mineru-vlm
```

也可以不改配置文件，在启动 parse server 时用命令行参数直连（见第 5 节的
`--vlm-server-url` / `--vlm-model`）。

## 5. 使用

MinerU 4.x 的解析走「doclib server → parse server」两层：`mineru parse`
是客户端，需要先有 parse server。本机验证过的完整流程：

```bash
# 1) 起 vLLM（第 3 节方式 A）
# 2) 写 ~/.mineru/config.yaml（第 4 节）
# 3) 起自托管 parse server（正式 CLI，等价于底层的
#    python -m mineru.parser.api_server）：
USE_HUB_KERNELS=0 MINERU_MODEL_SOURCE=modelscope \
  mineru-api --tier standard --port 16580 --preload-models \
  --vlm-server-url http://127.0.0.1:30000/v1 --vlm-model mineru-vlm

# 4) 起 doclib 并把自托管 parse server 注册进去
#    （config set 需要 doclib 在运行，配置存于 doclib 侧）：
mineru server start
mineru config set parse_server.local.mode self_hosted
mineru config set parse_server.local.self_hosted_url http://127.0.0.1:16580

# 5) 解析
mineru parse document.pdf --tier basic --pages 1-3 -o out-basic.md   # ONNX 小模型档
mineru parse document.pdf --pages 1-3 -o out-vllm.md                 # standard 档，走 vLLM
```

说明：

- `--tier` 取值 `flash | basic | standard | advanced`；basic 走本地 ONNX
  小模型（不碰 vLLM），standard 默认走 VLM（配了 server_url 即 http-client
  远程引擎）。省略 `--tier` 时默认 standard。实测：basic 档 3 页结构化正确；
  standard 档 3 页 5.9 秒、公式正确还原（`$N_{\mathrm{zero}}$`）。
- `mineru server start` 默认 managed 模式会自己拉 parse server 子进程，
  但其健康检查超时短于首次模型预载耗时，可能触发「3 次重启后禁用」的
  重启预算循环；`self_hosted` 模式由自己常驻 parse server、doclib 只探活，
  本机实测稳定。managed 模式的两个键：`parse_server.local.mode` /
  `parse_server.local.managed_tier`（默认 standard）。
- `mineru server status` 看 doclib；`curl -s localhost:16580/v1/tiers` 直接
  探 parse server。

检查 ONNX 小模型走 ROCm EP：

```bash
python -c "import onnxruntime; print(onnxruntime.get_available_providers())"
# 应包含 ROCmExecutionProvider
```

## 6. 自检查

```bash
# amdsmi 可导入模块来自所选的 python-rocm-arch-bundle 实现
python -c 'import amdsmi; print(amdsmi.__file__)'
# 期望 /usr/lib/python3.14/site-packages/amdsmi/__init__.py

# vLLM 是否在 ROCm 上正常工作（输出取决于所用 GPU 架构）
python -c 'from vllm.platforms.rocm import RocmPlatform; p=RocmPlatform(); print(p.get_device_capability())'
# 期望值取决于 GPU（如 gfx90a 为 9.0）

# torch / HIP
python -c 'import torch; print(torch.__version__, torch.version.hip)'
# 期望 2.15.0+rocm10.2.0 / 7.17.x
```

## 7. 历史记录（2026-12-04 时点快照，包名以当时为准）

- **已上 AUR**（lucas007，2026-12-04）：`mineru-rocm-gfx90a-git`、
  `python-pytorch-rocm-gfx90a-bin`、`python-vllm-rocm-aiter-gfx90a-git` 及
  MinerU 依赖包（docvortex / mineru-vl-utils / fastapi-offline 等）。
  2026-12-09 起 `python-pytorch-rocm-gfx90a` 接替 `-bin` 包（新 pkgbase，
  旧 -bin 走 AUR 合并请求），本包（`mineru-rocm`）为其架构无关
  副本。
- **端到端已实测**：vllm serve（gfx90a 检测 9.0）→ parse server →
  basic 与 standard 两档解析全部通过（含公式还原）。
- **依赖修复已入 umbrella、已推送 AUR**：vLLM 的完整 runtime 依赖链
  （cbor2/pyzmq/opentelemetry/xgrammar/llguidance 等数十个）、
  pytorch/mineru 增补的 depends、compressed-tensors 缺失的两个补丁文件。
- **独立 `amdsmi` 包未做成**：模块由 `python-rocm-gfx90a` 统一提供；
  `rocm-gfx90a-bin` 保留其无版本 `provides: amdsmi`（原生库包名镜像），
  与 python 层文件不冲突。
- 运行时要求：parse server 环境必须 `USE_HUB_KERNELS=0`（见文首 WARNING）。
- AUR 的 vLLM 包已验证可编译、可 import、RocmPlatform 识别 gfx90a（9.0），
  且已验证 serve + 端到端解析；但**不含 AITER gfx90a `.co` 内核**，也未跑
  tier-2 数值测试；这两项只有 mi210-vllm 的 Docker 镜像里有。若发现推理结果
  异常，请退回该镜像排查。
