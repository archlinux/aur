# xpad-beitong-dkms

[English](README.md)

`xpad-beitong-dkms` 为 Arch Linux 和 CachyOS 打包 Zixing Liu 的北通 KP 系列手柄 GIP 初始化补丁。**1.4-2 已发布到 [AUR](https://aur.archlinux.org/packages/xpad-beitong-dkms)。** AUR 页面上的上游地址指向本 GitHub 项目，可在这里查看源码和报告问题。构建已发布的包时，克隆 `https://aur.archlinux.org/xpad-beitong-dkms.git`，安装下述依赖后运行 `makepkg`。

## 源码与构建

本包固定 Linux 7.3.3、7.3.4 和 6.18.60 的三份原版 `xpad.c`。`makepkg` 校验 SHA-256 后，以零模糊匹配应用各自的补丁。`7.3.6-3-cachyos` 的原版 `xpad.c` 与 7.3.4 副本逐字节相同，因此共用同一份已审阅源码。DKMS 按精确内核版本选择随包源码。详见[来源记录](SOURCES.md)和 [7.3.6 核对结果](VALIDATION-7.3.6.md)。

构建需要 DKMS、`patch` 以及与目标内核匹配的 headers 和编译器。Clang 内核另需 LLVM 和 LLD。归档在 `/usr/src/xpad-beitong-1.4/` 下安装三份已打补丁的源码、`Makefile`、`Kbuild`、`dkms.conf` 和 `SOURCES.md`。Arch 的 DKMS 钩子负责登记、编译、安装和移除。可用 `dkms status` 检查各启动内核的安装状态。在运行中的内核上，`modinfo -F srcversion xpad` 显示磁盘上选中的模块指纹，`/sys/module/xpad/srcversion` 在模块加载后显示驻留模块的指纹。

Makefile 读取目标 `KDIR/.config` 选择 Clang（`LLVM=1`）或 GCC。手动构建可指定 `KDIR`、`KVER`、`LLVM=...` 或 `CC=...`。DKMS 传入目标路径与版本，`XPAD_LLVM=...` 可覆盖 DKMS 追加的 LLVM 参数，空值表示 GCC。

## 内核验证

1.4-2 收录以下 x86_64 精确内核版本。DKMS 会跳过表外版本，包括 `6.18.65-1-cachyos-lts` 和 `7.4.0-rc4-1-cachyos-rc`。

| 目标内核 | 编译工具链 | 已验证范围 |
|---|---|---|
| `7.3.6-3-cachyos` | Clang 23.1.5、LLD、ThinLTO | 1.4-2 隔离事务，宿主从 1.0-2 升级并加载模块 |
| `7.3.4-1-cachyos` | Clang 23.1.5、LLD、ThinLTO | 1.4-1 隔离事务，内核原用 Clang 23.1.4 |
| `6.18.60-2-cachyos-lts` | GCC 16.2.1、binutils | 1.4-1 隔离事务 |
| `7.3.4-arch1-2` | GCC 16.2.1、binutils | 1.4-1 隔离事务，使用已验签的 Arch 包 |
| `7.3.4-zen2-2-zen` | GCC 16.2.1、binutils | 1.4-1 隔离事务，使用已验签的 Arch 包 |
| `7.3.3-1-cachyos` | Clang 23.1.4、LLVM、ThinLTO | 历史 1.2 编译 |

隔离事务覆盖安装、升级、卸载和原版模块恢复。在 [GitHub 源码仓库](https://github.com/675076143/xpad-beitong-dkms)中可运行 `python tests/test_package.py` 做离线检查。详见 [1.4-2 验证](VALIDATION-7.3.6.md)、[1.4-1 事务记录](https://github.com/675076143/xpad-beitong-dkms/blob/master/ARCH-RELEASE-VALIDATION.md)和 [1.2 编译记录](https://github.com/675076143/xpad-beitong-dkms/blob/master/VALIDATION.md)。

装有相应 headers 时，运行 `python tests/validate_local.py /path/to/new-evidence 7.3.6-3-cachyos` 可在新目录中打包并编译模块。可以列出多个内核，省略内核参数则验证表中全部目标。

## 手柄实测

2026 年 12 月 1 日，KP40A 在 `7.3.6-3-cachyos` 上从接收器待机的 `20dd:5127` 切换为连接后的 `20bc:5127`。游戏接口绑定 `xpad`，驻留模块指纹与 1.4-2 的磁盘模块一致。操作者分别感受到了强、弱主马达震动。设备已声明按键、轴和震动能力，按键、摇杆与扳机事件、重连、重启及冷启动仍待实测。[Issue #7 真机记录](https://github.com/675076143/xpad-beitong-dkms/issues/7#issuecomment-7285379987)

KP70C1 Mint 的报告者已提供 USB 描述符。接收器待机为 `20dd:518b`、连接后为 `20bc:518b`，手动添加 ID 后仍无法使用。该型号还需采集实际驱动绑定、输入事件和初始化协议。详见 [Issue #2](https://github.com/675076143/xpad-beitong-dkms/issues/2)、[KP70C1 验证步骤](https://github.com/675076143/xpad-beitong-dkms/blob/master/KP70C1-VALIDATION.md)和 [Issue #1 的外部补丁调查](https://github.com/675076143/xpad-beitong-dkms/blob/master/docs/runtime-investigation.md)。

感谢 ilevnn 在 [PR #3](https://github.com/675076143/xpad-beitong-dkms/pull/3)、[PR #4](https://github.com/675076143/xpad-beitong-dkms/pull/4) 和 [PR #5](https://github.com/675076143/xpad-beitong-dkms/pull/5) 报告 GCC 构建、源码打包和重启问题。也感谢 MrDreadWolf 在 [Issue #2](https://github.com/675076143/xpad-beitong-dkms/issues/2) 提供 KP70C1 采集记录，以及 EvernightFedora 在 [Issue #1](https://github.com/675076143/xpad-beitong-dkms/issues/1) 提供 Fedora 补丁来源。
