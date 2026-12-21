# Maintainer: Mauricio Alexander Flórez <maflorezp@gmail.com>

pkgname=super-productivity-bin
_pkgname=super-productivity
pkgver=20.4.0
pkgrel=1
pkgdesc='A to-do list, time tracker and daily planner for focused personal work (binary release)'
arch=('x86_64')
url='https://super-productivity.com'
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'libcups'
  'libnotify'
  'libsecret'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=('libayatana-appindicator: system tray icon')
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-git")
options=('!strip' '!debug')
source=(
  "$pkgname-$pkgver.deb::https://github.com/super-productivity/super-productivity/releases/download/v$pkgver/superProductivity-amd64.deb"
  "$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/super-productivity/super-productivity/v$pkgver/LICENSE"
)
noextract=("$pkgname-$pkgver.deb")
sha256sums=('9c61c6eae916fcfd23cd1247d0f7a0a4a660ebd5b8ab9bf1e3712a41dd8a34c3'
            '2e279de19632b5694d24b0ac06fd5b837ec487bf821302d9ce195379850a5fcb')

package() {
  # A .deb is an ar archive; only data.tar.* matters, unpacked straight into pkgdir
  bsdtar -xOf "$pkgname-$pkgver.deb" 'data.tar.*' | bsdtar -xf - -C "$pkgdir"

  # Upstream ships some files as 666/777: drop group/other write permission
  chmod -R u+rwX,go+rX,go-w "$pkgdir/opt/Super Productivity"

  # What the Debian postinst does: link the launcher into /usr/bin. The wrapper
  # resolves itself with readlink -f, so it still finds superproductivity-bin in /opt
  install -d "$pkgdir/usr/bin"
  ln -s '/opt/Super Productivity/superproductivity' "$pkgdir/usr/bin/superproductivity"

  # Debian changelog, useless on Arch
  rm -rf "$pkgdir/usr/share/doc"

  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
