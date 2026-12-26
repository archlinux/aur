# Maintainer: Project maintainers
pkgname=wayloupe-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Wayland screen magnifier with lens and fullscreen modes'
url=https://github.com/jmylchreest/wayloupe
arch=(x86_64)
license=(MIT)
depends=(glibc libgcc)
provides=("wayloupe=$pkgver")
conflicts=(wayloupe wayloupe-git)
options=('!strip' '!debug')

source=(wayloupe-bin-0.1.3-x86_64-wayloupe-v0.1.3-x86_64-unknown-linux-gnu.tar.gz::https://github.com/jmylchreest/wayloupe/releases/download/v0.1.3/wayloupe-v0.1.3-x86_64-unknown-linux-gnu.tar.gz LICENSE)
sha256sums=(e2cadaa689481b582a5c17a8de5c8cf0dcea68285d4e648ff3e223ce1a5b5654 da106d17d8b5f2bf746fc85325502fbb2f5d71698448dbfbeab28dfaa9c129eb)

package() {
  install -Dm755 "$srcdir/wayloupe-v0.1.3-x86_64-unknown-linux-gnu/wayloupe" "$pkgdir/usr/bin/wayloupe"
  install -Dm644 "$srcdir/wayloupe-v0.1.3-x86_64-unknown-linux-gnu/README.md" "$pkgdir/usr/share/doc/wayloupe/README.md"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/wayloupe/LICENSE"
}
