# funasr-rocm-git 使用说明（ROCm python 栈）

FunASR 是阿里达摩院开源的语音识别工具箱（50+ 语言、说话人分离、VAD）。
本包把 FunASR 接到 ROCm python 栈上，主打 **`funasr` 命令行**——
输入音频文件，stdout 输出结构化结果，面向脚本与 agent 调用设计。
本包 GPU 架构无关：torch 栈由虚拟元包 `python-pytorch-rocm-arch-bundle` 的
实现提供，安装时按 GPU 选择具体实现即可。下文出现的 gfx90a 包名仅为
「已实测实现」的示例，换成其它架构实现同样适用。

## 1. 栈链条

| 包 | 作用 |
|---|---|
| `python-rocm-gfx90a` | 所选 ROCm python 层实现的示例：AMD SDK wheel 全量层，自带捆绑 ROCm 库与 amdsmi 绑定 |
| `python-pytorch-rocm-gfx90a` | torch 栈实现示例：AMD 预编译 torch 2.15 + 对应架构内核，provides `python-pytorch-rocm-arch-bundle` / `python-pytorch` / `python-torchaudio` |
| `funasr-rocm-git`（本包） | FunASR 本体，从 GitHub 钉定的 release tag 构建 |

本包只依赖虚拟元包 `python-pytorch-rocm-arch-bundle`——换成其他架构实现
（例如未来的 gfx110x 版）即可在其他 GPU 上运行，FunASR 本体不变。
所选实现 conflicts 通用 `python-pytorch`（CPU/CUDA 构建）等 torch 变体，
不会与它们混装。

## 2. 快速开始

```bash
# 最简：自动下载 SenseVoiceSmall（默认模型，~1GB，缓存在 ~/.cache/modelscope）
funasr 录音.wav

# JSON 输出（agent 解析推荐）
funasr 录音.wav -f json

# 字幕 / 纯时间戳 TSV
funasr 录音.wav -f srt -o ./subs/
funasr 录音.wav -f tsv

# 说话人分离 + 词级时间戳
funasr 会议.wav --spk --timestamps -f json

# 指定模型与语言
funasr 录音.wav --model paraformer --language zh
funasr 讲座.wav --model fun-asr-nano --hub hf      # LLM 模型，随包已依赖 transformers
```

内置四个模型 preset：`sensevoice`（默认）、`paraformer`、`paraformer-en`、
`fun-asr-nano`。设备默认自动：`torch.cuda.is_available()` 为真时用 `cuda:0`
（ROCm 栈上即 HIP GPU），否则回落 CPU；可用 `--device` 强制。

## 3. Agent 集成要点

- **stdout 只有结果**：模型加载、计时等进度信息一律走 stderr；
  加 `--verbose` 可看加载耗时明细。管道/重定向不需要过滤。
- **退出码**：0 成功；1 输入文件不存在等致命错误。
- **已知杂音**：Arch 的 `python-omegaconf` 与 `python-antlr4` 版本错配会在
  stdout 打两行 `ANTLR runtime and generated code versions disagree`
  （系统级打包问题，与 FunASR 无关）。agent 解析建议取最后一个 JSON 对象，
  或用 `-o` 把结果落盘后读文件。
- **`-f json` 的 schema**：

```json
{
  "text": "识别文本",
  "segments": [ {"start": 940, "end": 4900, "text": "分句",
                 "timestamp": [[940, 1200], ...], "speaker": 0} ],
  "timestamps": [[940, 1200], ...],
  "file": "asr_example_zh.wav",
  "model": "sensevoice",
  "language": "auto",
  "audio_duration_s": 5.547,
  "processing_s": 7.188
}
```

  时间戳单位为毫秒；`segments` 仅在有分句信息（srt/tsv/spk 或模型输出）时出现；
  `speaker` 仅在 `--spk` 时出现。
- **多文件**：位置参数可给多个音频，逐一转写；`-o` 时按输入文件名写同扩展名文件。
- **`funasr --version`** 打印版本（如 `funasr 1.4.29`）。

## 4. GPU 自检

```bash
python -c 'import torch; print(torch.__version__, torch.version.hip,
           torch.cuda.is_available(), torch.cuda.get_device_name(0))'
# 期望：2.15.0+rocm10.2.0 7.x... True <你的 GPU 型号>
```

## 5. 模型缓存与离线

- ModelScope（默认 `--hub ms`）：`~/.cache/modelscope/models/`
- HuggingFace（`--hub hf`）：`~/.cache/huggingface/hub/`

提前 `funasr xxx.wav --verbose` 跑一次即可完成下载；之后离线可用。

## 6. 依赖与已知边界

以下随包作为必选依赖安装，无需手动补装：

| 依赖 | 用途 |
|---|---|
| `python-transformers` | `--model fun-asr-nano` 及 Qwen/LLM 系列模型 |
| `python-hydra-core` | `funasr-train` / `funasr-hydra` / `funasr-export` 入口 |
| `python-tensorboardx` | `funasr-train` 训练日志 |
| `python-umap-learn` | cam++ 说话人日志的 UMAP 聚类后端 |

唯一的 optdepend 是 `python-vllm-rocm-arch-bundle`：FunASR JEV 模型的
vLLM 加速引擎（按 GPU 选择对应实现），不装不影响其余功能。

`import funasr` 对少数未随包安装的边缘模块仍是容错的（记录在
`funasr.get_import_errors()`，不中断）；只有真正调用到对应模型/入口才会报错。

## 7. 机制与维护

版本追踪、lilac 自动化、chroot 构建约束、虚拟元包（python-rocm-arch-bundle /
python-pytorch-rocm-arch-bundle）与各架构实现的关系，见本仓库
README.md / LILAC.md。
