# Maintainer: sohanemon <sohanemon@outlook.com>

pkgname=kanman
pkgver=1.2.2
pkgrel=1
pkgdesc="App-aware Kanata: switches layers for the focused app"
arch=('x86_64' 'aarch64')
url="https://github.com/sohanemon/kanman"
license=('MIT')
depends=('kanata')
makedepends=('cargo')
conflicts=('kanman-bin')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e691f8c153e6896e514ac7f650b50227f351a106e87ea667eb9252d82a69136d')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  cargo build --release --locked
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 target/release/kanman "${pkgdir}/usr/bin/kanman"
  if [[ -f LICENSE ]]; then
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
