# Maintainer: BlucherSKK <rus.bondarenko2007@gmail.com>

pkgname=gefach-dockapp-gfsystemtray
pkgver=1.0.32
pkgrel=1
_tag=1.0.32
pkgdesc='Window Maker-style system tray dockapp (wrapping hex-offset gradient) for Gefach'
arch=('x86_64')
url='https://github.com/BlucherSKK/Gefach'
license=('GPL-3.0-only')
depends=('gefach')
makedepends=('rust')
options=('!lto')
source=("${pkgname}-${_tag}.tar.gz::https://github.com/BlucherSKK/Gefach/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('0b68afa7b5765725a310b01ecd2347d783abe20504656148d92434170dad3008')

prepare() {
  cd "Gefach-${_tag#v}"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "Gefach-${_tag#v}"
  export CARGO_TARGET_DIR=target
  export GEFACH_VERSION="${pkgver}"
  cargo build --frozen --release -p gefach-dockapp-gfsystemtray
}

package() {
  cd "Gefach-${_tag#v}"
  install -Dm644 "target/release/libgefach_dockapp_gfsystemtray.so" "${pkgdir}/usr/lib/gefach/dockapps/gefach-dockapp-gfsystemtray.so"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
