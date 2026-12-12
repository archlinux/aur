# fastslm-rocm-git 使用说明（Arch Linux / ROCm）

## 一句话上手

```bash
fastslm-asr --sample          # 转录包内自带的英文样例（首次会自动下载约 12 GB 权重）
fastslm-asr /path/to/audio.wav
```

权重保存在 Hugging Face 缓存目录（`${HF_HOME}` 或默认
`~/.cache/huggingface/hub`），不会写入 `/data`。下载一次后后续离线可用。

## CLI

```
fastslm-asr [选项] 音频文件...

选项:
  --task {asr,ast,ssum,sqqa}   任务类型（默认 asr：语音转文字）
  --repo REPO                  Hugging Face 权重仓库（默认 okestro-ai-lab/FastSLM-ASR）
  --max-tokens N               最大生成 token 数（默认 256）
  --sample                     转录包内英文样例
  -v, --verbose                显示加载/生成进度
```

Examples:

```bash
fastslm-asr speech.ogg                # 语音转文字
fastslm-asr --task ssum meeting.wav   # 语音摘要
fastslm-asr -v a.wav b.wav            # 批量，一次加载模型
fastslm-asr --sample -v               # 首次运行能看到下载进度
```

支持的音频格式由 `librosa`/`ffmpeg` 决定（wav、flac、mp3、ogg 等均可），
内部统一重采样到 16 kHz。需要 ROCm 可用的 AMD GPU（比如 gfx90a / MI210），
`sycl`/CUDA 不在此包范围内。

## Python API

```python
from fastslm_loader import FastSLMInference

asr = FastSLMInference()             # 第一次会下载权重
print(asr.transcribe("speech.wav"))
print(asr.transcribe("meeting.wav", task="ssum"))
```

`FastSLMInference(cache_dir=...)` 可指定权重缓存位置；
`device="cpu"` 可强制 CPU（很慢）。

也仍然可以直接用上游研究代码：

```python
from models.model import FastSLM
```

## 为什么不是 `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`？

权重仓库的自定义代码基于 transformers 4.53，本机 transformers 5.x 在
嵌套 Qwen3 的 `tie_weights` 阶段会报
`Qwen3ForCausalLM has no attribute embed_tokens`。本包用安装的
`models.model.FastSLM` 类直接加载同一份 safetensors（1476/1476 张量完全匹配），
绕开该不兼容点，未对上游代码打任何补丁。

## 依赖

由包管理器自动安装：`python-pytorch-rocm-arch-bundle`（任选一个 ROCm torch
实现）、`python-transformers`、`python-peft`、`python-einops`、
`python-openai-whisper`、`python-numpy`、`python-huggingface-hub`、
`python-safetensors`、`python-librosa`。可选：`python-soundfile`、`ffmpeg`。
权重不在包内（4.7B 参数，约 12 GB），首次运行时从 Hugging Face 拉取。
