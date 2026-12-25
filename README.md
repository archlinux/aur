# qingjian-fcitx5-bin

[青简 Qingjian](https://github.com/qingjian-team/qingjian) —— 端侧整句模型的离线拼音输入法
（Rust Server + Fcitx5 插件 + 设置程序 + 随包词库/模型），自 `v0.4.1` 起基于上游 GitHub Releases 的
主 `deb` 与 `qingjian-fcitx5` 前端 `deb` 重打包。

## Install

```bash
paru -S qingjian-fcitx5-bin
systemctl --user enable --now qingjian-server.service
```

启用用户服务后重启 Fcitx5，在配置工具中取消「仅显示当前语言」并添加「青简」。设置程序可从应用菜单
（「青简设置」）或终端命令 `qingjian-settings` 启动。

设置程序使用内置渲染引擎，中文与界面字体由强依赖 `noto-fonts-cjk`、`noto-fonts` 提供；
候选窗彩色 Emoji 需安装可选依赖 `noto-fonts-emoji`。

`qingjian-server.service` 为用户级单元，默认不启用，由用户按需启用；升级后需重启该服务。

## 与 AUR 上其他青简包的关系

AUR 上已有 `fcitx5-qingjian-bin`、`fcitx5-qingjian-git`（同源，安装路径冲突），本包声明
`provides=('fcitx5-qingjian')` 与 `conflicts=`，互斥安装。

## 打包说明

- 仅支持 `x86_64`：上游仅发布 `x86_64` 的 Linux 构建。
- 使用双 `deb`（主包 + `qingjian-fcitx5` 前端包）：`noextract` 并在 `prepare()` 中分目录解包，
  将 Debian multiarch 路径 `/usr/lib/x86_64-linux-gnu/fcitx5/qingjian.so` 安装至 `/usr/lib/fcitx5/qingjian.so`；
  排除主包中的 IBus 组件与 `/usr/share/doc/`。
- `qingjian-server.service` 与 `.desktop` 直接使用上游主 `deb` 内置文件。
- 强依赖 `noto-fonts` 与 `noto-fonts-cjk`：渲染引擎不读取 fontconfig，仅按固定路径加载字体，
  缺少界面字体会直接退出，缺少中文字体无法渲染中文字符（详见 `docs/troubleshooting.md`）。
- 启用 `!debug`：上游二进制不含 DWARF 调试信息。

## Feedback

Issues and pull requests are welcome at [GitHub](https://github.com/awsl1414/aur-packages).
