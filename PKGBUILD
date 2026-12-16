# Maintainer: braytac <https://github.com/braytac>
# Built from source with Cargo.
pkgname=navicraft
pkgver=0.4.1
pkgrel=1
pkgdesc="Lightweight native Navicat alternative for MySQL, MariaDB and PostgreSQL: SSH tunnels, dual panel, data transfer, SQL autocomplete"
arch=('x86_64' 'aarch64')
url="https://github.com/braytac/navicraft"
license=('MIT OR Apache-2.0')
depends=('gtk3' 'openssl' 'glib2' 'gcc-libs' 'glibc' 'libxkbcommon' 'libglvnd' 'hicolor-icon-theme')
makedepends=('cargo' 'pkgconf')
optdepends=('openssh: SSH tunnels'
            'wayland: native Wayland windows')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9d43118270f767959be680518c4e589ae2854a36b68db585abab4d1e1b16aed2')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/navicraft "${pkgdir}/usr/bin/navicraft"
  install -Dm644 packaging/navicraft.desktop "${pkgdir}/usr/share/applications/navicraft.desktop"
  install -Dm644 packaging/navicraft.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/navicraft.png"
  install -Dm644 packaging/navicraft.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/navicraft.svg"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
