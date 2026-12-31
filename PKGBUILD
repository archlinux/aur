# Maintainer: BlucherSKK <rus.bondarenko2007@gmail.com>

pkgname=gefach-dockapp-gfscreensaver
pkgver=1.0.16
pkgrel=1
_tag=1.0.16
pkgdesc='Window Maker-style runtime-rendered mini screensaver dockapp (gears, donut, snow) for Gefach'
arch=('x86_64')
url='https://github.com/BlucherSKK/Gefach'
license=('GPL-3.0-only')
depends=("gefach=${pkgver}")
makedepends=('rust')
options=('!lto')
source=("${pkgname}-${_tag}.tar.gz::https://github.com/BlucherSKK/Gefach/archive/refs/tags/${_tag}.tar.gz")
sha256sums=('7c1000bd4b9dcc47daaf7e2a71fdb501a00c84668ba91567f109b63669dd7ced')

prepare() {
  cd "Gefach-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "Gefach-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export GEFACH_VERSION="${pkgver}"
  cargo build --frozen --release -p gefach-dockapp-gfscreensaver
}

package() {
  cd "Gefach-${_tag#v}"
  install -Dm644 "target/release/libgefach_dockapp_gfscreensaver.so" "${pkgdir}/usr/lib/gefach/dockapps/gefach-dockapp-gfscreensaver.so"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
