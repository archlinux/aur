# strata-rocm-gfx90a-git 使用说明（MI210 / gfx90a）

Strata 是 Niko1221 开源的本地推理引擎：引擎自带 OpenAI / Anthropic 兼容
API，配合上游 `terminal/` 终端应用或任意 OpenAI 客户端使用。本包把引擎接到
gfx90a 专用 ROCm 栈上：引擎源码钉在 3142b66（v0.2.17 之后 3 个提交），套用
wujian47/strata-gfx90a 的实验性 M1 HIP 补丁编译——HIP arch 固定 gfx90a
（Wave64），CPU 基线为可移植 AVX2+FMA+F16C+BMI2（加 `-DSTRATA_PORTABLE=OFF`
才按本机 CPU 编译，本包按补丁默认走可移植基线）。

## 1. 栈链条

| 包 | 作用 |
|---|---|
| `rocm-gfx90a-bin` 或官方 `rocm-hip-runtime` / `hipblas` | 系统 ROCm 用户态（/opt/rocm） |
| `strata-rocm-gfx90a-git`（本包） | HIP gfx90a 引擎 `strata` + 设备工具 `strata-device` |

本包只含引擎（M1 补丁的范围就是 engine/ 的 `strata` 与 `strata-device`
两个 target）；上游的终端 launcher、桌面应用（`terminal/`、`app/`）不在
补丁覆盖范围内，未打包。

## 2. 实验状态（务必先读）

补丁仓库 VALIDATION.md 的结论：ROCm 7.2.4 下完成编译、链接与主机策略测试，
GDN/QSA parity 与设备自检目标已就绪；**MI210 实机推理、IQ3_S 量化、并发与
性能仍待验证**。本包在 ROCm 10.2（官方 extra / rocm-gfx90a-bin）上编译通过，
并在本机 MI210 上跑通全部 GPU parity 测试（2026-12-04，11/11 通过；
`gdn_chunk_parity` 因 MI210 每 block 64 KiB 共享内存 < 66048 字节按设计跳过）。
上游评审跟踪在 Niko1221/Strata PR #6482。

## 3. 快速开始

```bash
# 设备自检：应列出 gfx90a、每 wave 64 lane
strata-device --list-devices

# 多卡机器选卡
HIP_VISIBLE_DEVICES=0 strata-device --list-devices
```

启动引擎（模型包需自行准备，参考上游 docs/MODELS.md 与 docs/ORCA.md；
gfx90a 补丁面向 IQ 系列量化）。`--serve` 起服务后按上游 ORCA.md 的
server JSON 接 OpenAI API。启动参数示例（照抄上游 AMD_HIP.md「Model and
serving configuration」，16 核机器上的烟测值，`--pool-workers` 按本机核数调）：

```bash
strata --serve \
  --pack packs/iq3xxs \
  --native /path/to/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_XXS-00001-of-00002.gguf \
  --ple-gguf /path/to/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_XXS-00002-of-00002.gguf \
  --mmap-experts --expert-profile terminal/data/expert-profile.bin --expert-cache auto \
  --prefill 512 --spec 4 --spec-min-p 0.5 --mtp mtp/rt \
  --max-context 4096 --kv int8 --pool-workers 15 \
  --adapt-every 0 --pcie-frac 0 --vram-reserve-mib 1024
```

模型准备工具（`iq_pack.py`、packs/ 目录等）在上游源码树里，本包不附带；
建议按上游 `setup.sh` 流程准备模型后再把路径喂给本包引擎。

## 4. GPU 验证（可选，源码级）

parity 测试不在包里（需要真卡运行）。本包打包时已验证一轮：构建
hip-gfx90a-tests preset 全部测试目标后在 MI210 上 `ctest --preset
hip-gfx90a-tests`，11/11 通过。要复跑可按补丁仓库 README 从源码构建，然后：

```bash
ctest --preset hip-gfx90a-tests --output-junit gfx90a-ctest.xml
```

`gdn_chunk_parity` 在每 block 共享内存不足 66048 字节时会跳过，属预期
（MI210 即如此）。

## 5. 相关文件

- `/usr/share/doc/strata-rocm-gfx90a-git/README.md` — 补丁仓库说明（应用与构建步骤）
- `/usr/share/doc/strata-rocm-gfx90a-git/VALIDATION.md` — 验证记录与 MI210 checklist
- 引擎上游：https://github.com/Niko1221/Strata （MIT）
