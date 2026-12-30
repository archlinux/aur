# Maintainer: lingdianshiren <ldsrwu@foxmail.com>
#
# 预构建包:直接取 ffyfox/dsh-desktop-linux 的 Release 里那份 Arch 包
# (dsh-desktop-linux-<pkgver>-<pkgrel>-<arch>.pkg.tar.zst)重新封装,本包不构建任何东西。
# 上游 deepseek-ai/deepseek-harness 自 0.3.0 起提供 Linux x64 AppImage(官网下载页
# download.deepseek.com/desktop/dsh-latest-linux-x64.AppImage,应用内更新),但官方仍只出
# AppImage,没有 deb/rpm/Arch 包;ffyfox/dsh-desktop-linux 在该桌面端基础上打补丁构建 Linux
# 产物,补齐 deb/rpm/Arch、aarch64 与 Linux 桌面体验(托盘、无边框/玻璃模式、CLI 命令菜单等)。
#
# 为什么取 zst 而不是同样提供的 deb/AppImage/rpm:该 fork 从 v0.2.2rc3 起也发布 Arch 包,
# 由它仓库根的 PKGBUILD 构建 —— 安装前缀(/opt/deepseek-harness-desktop)、/usr/bin 符号链接、
# .desktop 内容、AppArmor profile、依赖与 .install 判断全是该 fork 定下的那一套。此前本包封装
# deb,必须把 deb 载荷里的 "/opt/DeepSeek Harness" 前缀改成本包前缀、自己重写 .desktop 与
# profile;换成 zst 后这些改写全部消失,本包只剩两件事:剥掉该 fork 包自己的 pacman 元数据,
# 把载荷里的许可证放到本包名下。
#
# 载荷自带 Electron、Node、CPython、Office Python wheels 与 pnpm,运行时除下列共享库外不需要
# 系统提供任何东西。Electron 的 Fuses 已禁用 NODE_OPTIONS 与 ELECTRON_RUN_AS_NODE。

pkgname=dsh-desktop-linux-bin
# 版本串与该 fork 的 Arch 包逐字一致(它的 pkgver 拼法不带点,如 0.4.0rc1)。本包此前跟随 deb
# 文件名写成 0.3.0alpha.1,而 vercmp 认定 0.3.0alpha1 < 0.3.0alpha.1,所以换版本串时必须用
# epoch,否则 pacman 看到的是降级。epoch 只需这一次,之后跟着该 fork 的版本串走即可。
pkgver=0.4.1alpha1
pkgrel=1
epoch=1
pkgdesc='Official DeepSeek Harness desktop packaging ported to Linux (prebuilt)'
arch=('x86_64')
url='https://github.com/ffyfox/dsh-desktop-linux'
license=('MIT')
# 解释器与共享库。载荷的 .PKGINFO(本包不复用)列的是同一组依赖;这里额外保留 glibc(直接
# 依赖)、libxss,以及提供 libblkid/libmount 的 util-linux-libs。libxcrypt-compat 提供
# libcrypt.so.1,捆绑 CPython 的 _crypt 模块仍然链接它。libdbusmenu-glib 是 dlopen 而非
# NEEDED:缺了它托盘图标还在、右键菜单是空的,即没有退出入口。
depends=('glibc' 'gtk3' 'alsa-lib' 'at-spi2-core' 'dbus' 'libdbusmenu-glib' 'libnotify'
         'libsecret' 'libxss' 'libxtst' 'nss' 'util-linux-libs' 'xdg-utils'
         'libxcrypt-compat')
# 目录选择器在运行时查找原生对话框助手,两者都没装时回落到 Electron 自带对话框。
optdepends=('zenity: native directory dialogs on GTK desktops'
            'kdialog: native directory dialogs on Plasma')
# 与 deepseek-harness-desktop(从官方源码构建的 AUR 包;官方 AppImage 重打包也 provide
# 这个名)撞 /usr/bin/deepseek-harness 与 hicolor 的 deepseek-harness.svg;与 ffyfox 自己
# 发布的 Arch 包 dsh-desktop-linux 撞几乎全部安装路径。pacman 遇到已被其他包占用的文件会
# 直接拒装,声明冲突让它先提示。
conflicts=('deepseek-harness-desktop' 'dsh-desktop-linux')
# 预构建载荷:不能 strip(Electron 自身的文件无法重新打包),1.2 GiB 的自带运行时也不需要 debug 包。
options=('!strip' '!debug' '!emptydirs')
install="$pkgname.install"

# 资产文件名里的架构词与该 fork 自己的 pkgrel。版本的事实源是 pkgver,这两个变量只用来拼资产
# URL;该 fork 若用同一个 pkgver 重建(只改 pkgrel),自动检查看不出变化,需要手工更新 _assetrel。
_assetrel=1
_assetarch=x86_64

source=("dsh-desktop-linux-$pkgver-$_assetrel-$_assetarch.pkg.tar.zst::https://github.com/ffyfox/dsh-desktop-linux/releases/download/v$pkgver/dsh-desktop-linux-$pkgver-$_assetrel-$_assetarch.pkg.tar.zst")
# makepkg 按 file(1) 的输出选解包方式,.pkg.tar.zst 会被它当普通 tar 解开 —— 1.2 GiB、3.5 万个
# 文件,还混进该 fork 包自己的 .PKGINFO/.MTREE。本包自己解到暂存目录,所以禁止它解。
noextract=("dsh-desktop-linux-$pkgver-$_assetrel-$_assetarch.pkg.tar.zst")
sha256sums=('6ea8d44e5d4f88524712a8b1e682170ca5d3d7396fb2c806d614213aec89dc55')

package() {
  cd "$srcdir"

  local asset="dsh-desktop-linux-$pkgver-$_assetrel-$_assetarch.pkg.tar.zst"

  # 该 fork 的 zst 本身就是一份 pacman 包:根下那四个点文件是它自己的包元数据,与本包无关。
  # 先解到暂存目录,剥掉之后只留载荷(opt/ usr/ etc/,其中 /usr/bin/deepseek-harness 是绝对符号链接)。
  rm -rf payload
  mkdir payload
  bsdtar -xf "$asset" -C payload
  rm -f payload/.PKGINFO payload/.MTREE payload/.BUILDINFO payload/.INSTALL

  cp -a payload/. "$pkgdir"/

  # 许可证按本包名放,内容与文件名原样取自载荷(该 fork 把它放在 /usr/share/licenses/dsh-desktop-linux)。
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/licenses/dsh-desktop-linux/LICENSE" \
     "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  rmdir "$pkgdir/usr/share/licenses/dsh-desktop-linux"
}
