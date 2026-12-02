# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact@pml68.dev>

pkgname=dbml-ui-git
_pkgname=${pkgname%-git}
pkgver=1.0.0.r0.g5e2a771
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
  git
  cargo
)
options=('!lto' '!strip' '!debug')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url")
sha256sums=('SKIP')

prepare() {
  cd "${_pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

pkgver() {
  cd "${_pkgname}"
  (
    set -o pipefail
    git describe --long --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

build() {
  cd "${_pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix $srcdir=src"
  cargo build --frozen --release
}

check() {
  cd "${_pkgname}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${_pkgname}"

  install -Dm755 "target/release/$_pkgname" "${pkgdir}/usr/bin/$_pkgname"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"

  for px in {16,32,48,128,256}; do
    install -Dm644 "icons/app-icon-$px.png" "${pkgdir}/usr/share/icons/hicolor/${px}x${px}/apps/$_pkgname.png"
  done
  
  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/$_pkgname.desktop" <<DESKTOP
  [Desktop Entry]
  Type=Application
  Name=DBML-UI
  Comment=DBML diagram editor
  Exec=dbml-ui
  Icon=dbml-ui
  Categories=Development;Database;
DESKTOP
}
