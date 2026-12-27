# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=prism-tui-bin
pkgver=0.3.0
pkgrel=2
pkgdesc='Terminal user interface for Prism Launcher'
arch=('x86_64')
url='https://github.com/OneNoted/Prism-TUI'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('prismlauncher: the launcher it controls')
provides=('prism-tui')
conflicts=('prism-tui')
options=('!debug')
source=(
  "$url/releases/download/v$pkgver/prism-tui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz"
  "LICENSE-$pkgver::$url/raw/v$pkgver/LICENSE"
)

package() {
  install -Dm755 prism-tui "$pkgdir/usr/bin/prism-tui"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
sha256sums=('f1e47b2eefc4dc1cf13f2bf7fcd92dbf3d6d3fa95652b63143704f434b9e3d14'
            'b65db193e1889c2fc3529ddacbc78678a56394c1873804ae38267885da984b16')
