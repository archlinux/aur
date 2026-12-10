# easytier-gui-pre-bin

[EasyTier](https://github.com/EasyTier/EasyTier) 图形界面（Tauri）的 **pre-release** 渠道预编译包：上游 releases 列表中最新的 prerelease（排除滚动的 nightly）。
从官方 `easytier-gui_<ver>_<arch>.deb` 重打包，支持 x86_64、aarch64。

只含 `easytier-gui`；命令行与服务端请装同渠道的 `easytier-pre-bin`。
与 `easytier-gui`、`easytier-gui-bin` 及另一渠道 `easytier-gui-nightly-bin` 互斥。

## 依赖

`depends` 依据二进制的 `NEEDED` 与 deb 的 `Depends` 整理：gtk3、webkit2gtk-4.1、libsoup3、glib2、cairo、
gcc-libs、gdk-pixbuf2、dbus、hicolor-icon-theme、polkit（`pkexec` 提权创建 TUN）。托盘库 `libayatana-appindicator` 由程序 `dlopen` 加载，
不在 `NEEDED` 中，但缺失时托盘无法初始化，所以也列入 `depends`。

## 打包说明

- 上游 `.desktop` 的 `Categories` 为空，安装时补为 `Network;`，`Name` 改为 `EasyTier`。
- 许可证 LGPL-3.0，`LICENSE` 取自上游仓库。
