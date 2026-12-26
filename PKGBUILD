# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact@pml68.dev>

pkgname=dbml-ui
pkgver=1.0.0
pkgrel=2
pkgdesc='Database schema diagram editor using DBML'
arch=(x86_64)
url='https://github.com/BoilingSoup/DBML-UI'
license=('MIT')
depends=(
  libgcc
  glibc
  hicolor-icon-theme
  gtk3
)
makedepends=(
  cargo
)
options=('!lto' '!debug')
provides=("${pkgname}")
conflicts=("${pkgname}")
source=("${pkgname}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ed193cb120e1ee2fef247949ea11e2e16677677aee45f654a43ef611ba3a4e4f')

prepare() {
  cd "DBML-UI-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "DBML-UI-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix ${srcdir}=src"
  cargo build --frozen --release
}

check() {
  cd "DBML-UI-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "DBML-UI-${pkgver}"

  install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  for px in {16,32,48,128,256}; do
    install -Dm644 "icons/app-icon-${px}.png" "${pkgdir}/usr/share/icons/hicolor/${px}x${px}/apps/${pkgname}.png"
  done
  
  install -Dm644 packaging/flatpak/io.github.boilingsoup.dbmlui.desktop "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
}
