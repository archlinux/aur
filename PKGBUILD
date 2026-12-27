# Maintainer: levinion <levinnion@gmail.com>
pkgname=fzfmenu
epoch=1
pkgver=0.6.1
pkgrel=1
pkgdesc="An application launcher based on fzf"
url="https://github.com/levinion/fzfmenu"
arch=('x86_64' 'aarch64')
license=('GPL-3.0-only')
depends=('fzf')
makedepends=('cargo')
conflicts=('fzfmenu-bin' 'fzfmenu-git')
source=("fzfmenu-${pkgver}.tar.gz::https://github.com/levinion/fzfmenu/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2ed3263656b1f489411bc68c2e621cded5360d4f5b1f568980db5851e2bb862a')

build() {
  cd "${srcdir}/fzfmenu-${pkgver}" && cargo build --release --locked
}

package() {
  install -Dm755 "${srcdir}/fzfmenu-${pkgver}/target/release/fzfmenu" "$pkgdir/usr/bin/fzfmenu"
  install -Dm644 "${srcdir}/fzfmenu-${pkgver}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
