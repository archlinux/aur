# solomd

[SoloMD](https://github.com/zhitongblog/solomd) —— 轻量的本地优先 Markdown 与纯文本编辑器
（Tauri 2 + Vue 3），从上游 GitHub Releases 的 deb 安装包打包。

## Install

```bash
paru -S solomd
```

支持 x86_64 与 aarch64。与 AUR 上同一上游的 `solomd-bin`、`solomd-arch-bin` 互斥，
两者不能共存：已安装其中任一包时，安装本包会提示移除此前的包。

包内同时提供 `solomd-mcp`（MCP server），可供 Claude Desktop / Claude Code 等客户端
读取本地笔记库。

命令行 `solomd open/list/search/export` 由上游 `scripts/solomd` 脚本提供（非本包安装），
可用官方安装器获取：

```bash
curl -fsSL https://raw.githubusercontent.com/zhitongblog/solomd/main/scripts/install-cli.sh | bash
```

## Feedback

Issues and pull requests are welcome at [GitHub](https://github.com/awsl1414/aur-packages).

If this package helps you, consider giving us a ⭐!
