# Maintainer: BlucherSKK <rus.bondarenko2007@gmail.com>

pkgname=gefach-dockapp-gfscreensaver
pkgver=1.0.30
pkgrel=1
_tag=1.0.30
pkgdesc='Window Maker-style runtime-rendered mini screensaver dockapp (gears, donut, snow) for Gefach'
arch=('x86_64')
url='https://github.com/BlucherSKK/Gefach'
license=('GPL-3.0-only')
depends=('gefach')
makedepends=('rust')
options=('!lto')
source=("${pkgname}-${_tag}.tar.gz::https://github.com/BlucherSKK/Gefach/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('8433e7d4572e9bd5f52f4c834769dd2f622939cb20ebb580512f34ee7e1668e1')

prepare() {
  cd "Gefach-${_tag#v}"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "Gefach-${_tag#v}"
  export CARGO_TARGET_DIR=target
  export GEFACH_VERSION="${pkgver}"
  cargo build --frozen --release -p gefach-dockapp-gfscreensaver
}

package() {
  cd "Gefach-${_tag#v}"
  install -Dm644 "target/release/libgefach_dockapp_gfscreensaver.so" "${pkgdir}/usr/lib/gefach/dockapps/gefach-dockapp-gfscreensaver.so"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
