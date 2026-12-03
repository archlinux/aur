# qingjian-fcitx5-bin

[青简 Qingjian](https://github.com/qingjian-team/qingjian) —— 端侧整句模型的离线拼音输入法
（Rust Server + Fcitx5 插件 + 设置程序 + 随包词库/模型），从上游 GitHub Releases 的
Linux tarball 重打包。

## Install

```bash
paru -S qingjian-fcitx5-bin
systemctl --user enable --now qingjian-server.service
```

装完重启 Fcitx5，在配置工具里取消「仅显示当前语言」后添加「青简」。设置程序在应用菜单里
（「青简设置」），或直接运行 `qingjian-settings`。

`qingjian-server.service` 是用户级单元，不默认启用：登录界面这类会话不需要输入法引擎，
由用户按需启用（`loginctl enable-linger` 可选，用于未登录时保持运行）。升级后需重启该服务。

## 与 AUR 上其他青简包的关系

AUR 上已有他人维护的 `fcitx5-qingjian-bin`、`fcitx5-qingjian-git`，与本包同源、同样安装
`/usr/lib/fcitx5/qingjian.so` 与 `qingjian-server.service`。本包声明
`provides=('fcitx5-qingjian')` 与 `conflicts=`，三者不能共存。

## 打包说明

- 只打 x86_64：上游仅发布 `x86_64` 的 Linux 构建
- 随包词库与模型约 237 MB，构建时由上游 `tools/release/dicts-fetch.py` /
  `models-fetch.py` 按锁文件核对 tarball 内的下载缓存后解开；缓存命中时离线，
  缺失或哈希不符时会回退 gitee/github 镜像下载
- 构建期 strip 后体积减少约 5 MB；上游二进制无 DWARF，故不开 debug 包
- 设置程序的 `.desktop` 装上游 tarball 内那份（`apps/settings/linux/`）；
  systemd 用户服务 tarball 没有，由本包提供

## Feedback

Issues and pull requests are welcome at [GitHub](https://github.com/awsl1414/aur-packages).

If this package helps you, consider giving us a ⭐!
