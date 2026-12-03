# orca-ide

[Orca](https://github.com/stablyai/orca) —— Stably AI 的并行 agent 开发环境（Electron），
从上游 GitHub Releases 的 deb 安装包打包。

## Install

```bash
paru -S orca-ide
```

与 AUR 上同一应用的 `orca-ide-bin`、`orca-ade-bin`、`onorca-bin`、`stably-orca`、
`stably-orca-bin`、`stably-orca-git` 互斥，安装时会自动替换。

完整分发装在 `/opt/Orca`，自带上游 Electron 运行时，不依赖系统的 `electron*` 包。
本包按主机架构剔除无关平台的预编译产物（`orcad-template/targets`、`ripgrep`、
koffi 的 musl 目录）。

## 使用

菜单里的 Orca 直接打开图形界面。终端里 `orca-ide` 是 CLI，画面板与窗口要用 `open` 子命令：

```bash
orca-ide open                 # 启动图形界面并等待运行时就绪；已有窗口时不会重复启动
orca-ide status               # 检查运行时状态
orca-ide serve                # 无窗口的 headless 运行时
orca-ide agent-context        # 打印可供 agent 使用的命令清单
```

命令行直接起窗口可以用 `/usr/bin/orca-ide-gui`，它与菜单入口指向同一个 Electron 主程序，
传入文件路径或 `orca://` 链接时交给已运行的实例处理。`orca-ide --help` 列出全部子命令。

`/usr/bin/orca-ide` 只提供 CLI：无参数运行会打印帮助后退出，是上游为无桌面主机设计的形态。

## 数据目录

`~/.config/orca`：项目、会话、GitHub 凭据与终端历史。

请通过包管理器升级。上游自带的应用内更新器会拉取完整运行时并覆盖 `/opt/Orca`，
与包管理器的文件归属冲突；升级请用 `paru -Syu`，不要使用应用内安装器。

## Feedback

Issues and pull requests are welcome at [GitHub](https://github.com/awsl1414/aur-packages).

If this package helps you, consider giving us a ⭐!
