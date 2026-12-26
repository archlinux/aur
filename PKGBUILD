# Maintainer: lingdianshiren <ldsrwu@foxmail.com>
#
# 预构建包:直接取 lingdiansr/ipclue Release 的 Arch 包
# (ipclue-<pkgver>-<pkgrel>-x86_64.pkg.tar.zst)重新封装,本包不构建任何东西。
# 上游包由 packaging/arch/PKGBUILD.in 在 archlinux 容器里构建,文件布局与
# systemd/D-Bus/sysusers 单元随上游走。
#
# 依赖按二进制 NEEDED 精确声明:上游 .PKGINFO 里的 gcc-libs 已拆分,这里换 libgcc;
# jq 是运行时子进程,systemd/dbus 提供单元、sysusers、D-Bus 策略与激活文件。

pkgname=ipclue-bin
pkgver=0.3.5
pkgrel=1
pkgdesc="GeoClue2-compatible IP location service (prebuilt upstream Arch package)"
arch=('x86_64')
url="https://github.com/lingdiansr/ipclue"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'jq>=1.8.2' 'systemd' 'dbus')
conflicts=('geoclue' 'ipclue')
provides=('geoclue' 'ipclue')
backup=('etc/ipclue/config.toml')
install=ipclue-bin.install
options=('!strip' '!debug')

# 上游 Release tag 与资产名同版本(ipclue-<pkgver>-<pkgrel>-x86_64.pkg.tar.zst)。
# 资产文件名里的 pkgrel 单独跟;上游若用同一个 pkgver 重建(只改 pkgrel),
# nvchecker 不会报更新,需要手工更新 _assetrel 并重算校验和。
_assetrel=1
_asset="ipclue-$pkgver-$_assetrel-$CARCH.pkg.tar.zst"
source=("$_asset::https://github.com/lingdiansr/ipclue/releases/download/v$pkgver/$_asset")
sha256sums=('40951adee20d80a4e59d1ff5f6e0acf68efb6c3bb582e330d62896ff574500d5')
# makepkg 会按 file(1) 把 .pkg.tar.zst 当普通 tar 解包并带入上游的
# .PKGINFO/.INSTALL/.MTREE/.BUILDINFO;本包自己解到暂存目录后剥掉元数据。
noextract=("$_asset")

package() {
  cd "$srcdir"

  rm -rf payload
  mkdir payload
  bsdtar -xf "$_asset" -C payload
  rm -f payload/.PKGINFO payload/.MTREE payload/.BUILDINFO payload/.INSTALL

  cp -a payload/. "$pkgdir"/

  # 许可证按本包名放到 Arch 标准位置;其余文档保留上游路径
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  mv "$pkgdir/usr/share/doc/ipclue/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
