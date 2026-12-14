# 搜狗候选框定位修复

适用于 Arch Linux x86_64 上的 KDE Plasma Wayland。附加包依赖 `fcitx5-sogou`。前台原生 Wayland 应用向 KWin 提供有效的文字光标位置时，搜狗候选框会自动跟随。切换焦点会清除旧坐标。没有有效坐标时，完全越界的候选面板仍会被移回屏幕。

## 系统安装和登录自启

包安装到 `/usr`，并注册到系统范围的 `plasma-workspace-wayland.target`。每个用户登录 KDE Wayland 时，自己的 systemd 用户实例会启动服务，使用当前会话的 KWin、XWayland 和 `/run/user/<UID>/cpis-candidate-position`。

如果之前用的是同名手工服务，请在安装前停用它并备份用户单元，以免它覆盖包提供的版本。只在 `~/.config/systemd/user/cpis-candidate-position.service` 是先前的手工单元时执行这一步。

```sh
systemctl --user disable --now cpis-candidate-position.service
mv --no-clobber ~/.config/systemd/user/cpis-candidate-position.service \
  ~/.config/systemd/user/cpis-candidate-position.service.before-pkg
```

可用 AUR 助手构建和安装修复包及其依赖。

```sh
yay -S fcitx5-sogou-caret-fix
```

下次登录 KDE Wayland 会自动启动。若要在当前 KDE Wayland 会话里立即启用，以普通用户重载并启动。`FragmentPath` 应指向 `/usr/lib/systemd/user/cpis-candidate-position.service`。

```sh
systemctl --user daemon-reload
systemctl --user restart cpis-candidate-position.service
systemctl --user show -p FragmentPath -p ActiveState cpis-candidate-position.service
```

单个用户可以通过 `systemctl --user mask --now cpis-candidate-position.service` 关闭自己的实例，使用 `systemctl --user unmask cpis-candidate-position.service` 恢复下次登录自启。

## 更新和卸载

光标插件使用 KWin 私有接口。相关依赖的 pacman 升级事务完成后，包内的 hook 会检查当前构建是否仍匹配。需要重建且已安装可选工具 `cmake`、`gcc`、`make` 和 `pkgconf` 时，服务以专用系统用户编译插件，在独立的 Wayland 会话验证光标移动，再将可用构建写入 `/var/cache/fcitx5-sogou-caret-fix`。

下次登录时，服务优先使用匹配当前库的已验证构建。系统缓存缺失且随包构建不匹配时，有构建工具就会在用户缓存中按需重建。运行中的 KWin 仍使用升级前的库时，继续使用原会话，不会为加载插件而重启桌面。缺少构建工具或新插件验证失败时，继续防止候选框完全越界。

包依赖允许 KWin 和 Qt 正常升级。插件加载时核对当前运行的 KWin、Qt 以及构建时记录的共享库哈希，KWin 当初编译时使用的 Qt 版本可以和当前运行版本不同。

后台构建的状态可用 `journalctl -u cpis-caret-prebuild.service` 查看，当前用户的加载状态可用 `journalctl --user -u cpis-caret-rebuild.service` 查看。

卸载前先在各个正在使用该服务的会话中停用实例，以便服务停止时从 KWin 卸载脚本。卸载包会一并移除系统登录自启链接。

```sh
systemctl --user stop cpis-candidate-position.service
sudo pacman -R fcitx5-sogou-caret-fix
```

如需回到手工安装，把用户单元备份改回原文件名，执行 `systemctl --user daemon-reload` 后重新启用。

## 许可证

本仓库的修复源码和打包文件使用 [GPL-2.0-or-later](LICENSE)，你可以选择 GPL 第 2 版或任何后续版本。搜狗输入法由 `fcitx5-sogou` 依赖包提供。
