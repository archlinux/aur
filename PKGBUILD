# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact@pml68.dev>

pkgname=dbml-ui
pkgver=1.0.0
pkgrel=1
pkgdesc='Database schema diagram editor using DBML'
arch=(x86_64)
url='https://github.com/BoilingSoup/DBML-UI'
license=('GPL-3.0-or-later')
depends=(
  gcc-libs
  glibc
  openssl
  gtk3
)
makedepends=(
  cargo
)
options=('!lto' '!strip' '!debug')
provides=("$pkgname")
conflicts=("$pkgname")
source=("$pkgname.zip::$url/archive/refs/tags/v$pkgver.zip")
sha256sums=('31e7cab29370eb86b2aa149102558ace530d880c2538f3badca31dbb7bfb1b65')

prepare() {
  mv "DBML-UI-${pkgver}" "${pkgname}"

  cd "${pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "${pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix $srcdir=src"
  cargo build --frozen --release
}

check() {
  cd "${pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${pkgname}"

  install -Dm755 "target/release/$pkgname" "${pkgdir}/usr/bin/$pkgname"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  for px in {16,32,48,128,256}; do
    install -Dm644 "icons/app-icon-$px.png" "${pkgdir}/usr/share/icons/hicolor/${px}x${px}/apps/$pkgname.png"
  done
  
  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/$pkgname.desktop" <<DESKTOP
  [Desktop Entry]
  Type=Application
  Name=DBML-UI
  Comment=DBML diagram editor
  Exec=dbml-ui
  Icon=dbml-ui
  Categories=Development;Database;
DESKTOP
}
