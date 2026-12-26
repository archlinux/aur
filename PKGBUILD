# Maintainer: Project maintainers
pkgname=wayloupe-bin
pkgver=0.1.2
pkgrel=1
pkgdesc='Wayland screen magnifier with lens and fullscreen modes'
url=https://github.com/jmylchreest/wayloupe
arch=(x86_64)
license=(MIT)
depends=(glibc libgcc)
provides=("wayloupe=$pkgver")
conflicts=(wayloupe wayloupe-git)
options=('!strip' '!debug')

source=(wayloupe-bin-0.1.2-x86_64-wayloupe-v0.1.2-x86_64-unknown-linux-gnu.tar.gz::https://github.com/jmylchreest/wayloupe/releases/download/v0.1.2/wayloupe-v0.1.2-x86_64-unknown-linux-gnu.tar.gz LICENSE)
sha256sums=(fd99f88cff934da8bf4d4d69527605b1051b19625623f8b5a0377201640b518e da106d17d8b5f2bf746fc85325502fbb2f5d71698448dbfbeab28dfaa9c129eb)

package() {
  install -Dm755 "$srcdir/wayloupe-v0.1.2-x86_64-unknown-linux-gnu/wayloupe" "$pkgdir/usr/bin/wayloupe"
  install -Dm644 "$srcdir/wayloupe-v0.1.2-x86_64-unknown-linux-gnu/README.md" "$pkgdir/usr/share/doc/wayloupe/README.md"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/wayloupe/LICENSE"
}
