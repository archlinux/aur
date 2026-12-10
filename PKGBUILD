# Maintainer: Byson94 <byson94wastaken@gmail.com>
pkgname=ewwii
pkgver=0.10.0
pkgrel=2
pkgdesc="Eww fork with focus on extensibility, flexibility, and power."
arch=('x86_64')
url="https://github.com/Ewwii-sh/ewwii"
license=('GPL-3.0-only')
depends=('gtk4' 'gtk4-layer-shell')
makedepends=('cargo' 'gtk4' 'pkgconf' 'gtk4-layer-shell' 'graphene')
conflicts=('ewwii')
source=("https://github.com/Ewwii-sh/ewwii/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a4fcd63f7174bceee32a01e0f9b39e3651857d5e550035fedc7afb75679b89b2')

build() {
  cd "$srcdir/${pkgname}-${pkgver}"
  cargo build --release --locked
}

package() {
  cd "$srcdir/${pkgname}-${pkgver}"
  install -Dm755 "target/release/ewwii" "$pkgdir/usr/bin/ewwii"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
