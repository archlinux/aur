# skills-manager-fork-git

从 https://github.com/YageGeng/skills-manager 的 main 分支构建 GUI 与 CLI。
fork 跟踪 xingkongliang/skills-manager 的上游代码；本配方使用固定依赖升级补丁，保留 KDE Plasma / Wayland 系统标题栏支持。

## 与上游的差异

- tauri-wayland.patch 升级并锁定稳定 Tauri 2、对应前端 API 和插件，使用 Tao 0.37.3。
  Tao >= 0.36.0 在 KWin 支持服务端装饰时不再应用 GTK 客户端装饰，对应上游 issue #555。
- PR #547 已合入，但它仅移除前端多余的 28px 留白，不能代替上述装饰修复。
- 系统 OpenSSL 兼容升级、OPENSSL_NO_VENDOR=1 和 !lto 避免 Arch OpenSSL 4 / GCC LTO 与 Rust LLVM 链接冲突。
- 更新仍保留上游 1.46.0 的 CLI 和功能变更。补丁应用失败时会终止构建，不会忽略修复。

## 安装

    paru -S skills-manager-fork-git

也可以安装 base-devel 及配方声明的依赖后，以普通用户运行 makepkg -si。
本包与 skills-manager、skills-manager-bin、skills-manager-git 冲突，不应同时安装。

维护者负责 fork 源码打包，应用开发由上游负责。
本次构建验证架构为 x86_64，aarch64 尚未实测；GUI 在 KDE Wayland 的实际显示尚未验证。
