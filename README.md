# vtype-linux-git

[VType Linux](https://github.com/zhl-HFUT/vtype-linux) —— 在 Fcitx5 里运行微信输入法
官方 Android 引擎。本包跟踪上游 `main` 分支（上游无 tag、无 release）。

## 安装

```bash
paru -S vtype-linux-git
sudo vtype-setup
```

`vtype-setup` 首次运行时从腾讯官方服务器下载 APK（约 214 MB），校验固定 SHA-256，
再在本机修补引擎库并把词库安装到 `/usr/lib/wetype-ime/arm64`。引擎与词库归腾讯所有，
**不随包分发**；重复执行安全，已安装的词库不会被覆盖。

完成重启 Fcitx5，在输入法配置中添加「微信拼音」。

## 架构

| 架构 | 引擎运行方式 | 构建工具链 |
| --- | --- | --- |
| x86_64 | `qemu-user` 转译 ARM64 | AUR `android-ndk` |
| aarch64 | 原生（解释器指向包内 bionic linker64） | 系统 `clang` + 下载的 NDK sysroot |

x86_64 依赖 `qemu-user`；aarch64 不需要。

## 云功能（可选）

云候选、个人词库同步、常用语需要先把本机与手机/Mac 关联：

```bash
npm install -g @mkdir700/wxc        # 需要 nodejs >= 22
vtype-cloud pair --code 六位关联码
vtype-cloud enable --timer
```

剪贴板互通、语音输入均为可选且默认关闭，启用后会把相应内容发给官方服务器。
完整说明见上游 [docs/](https://github.com/zhl-HFUT/vtype-linux/tree/main/docs)。

## 其他命令

```bash
vtype-demo nihao          # 在终端里试打
vtype-cloud status        # 查看关联与云功能状态
```

## 与 fcitx5-wetypex 的冲突

`fcitx5-wetypex` 是另一个把微信输入法接进 Fcitx5 的项目，两者同时安装会出现两个
「微信拼音」输入法项并争用引擎数据，本包声明 `conflicts` 阻止共存。

## Feedback

Issues and pull requests are welcome at [GitHub](https://github.com/awsl1414/aur-packages).

If this package helps you, consider giving us a ⭐!
